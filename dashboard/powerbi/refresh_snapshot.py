"""Rebuild the embedded summary tables after running the eight notebooks."""
from pathlib import Path
import base64
import gzip
import json
import pandas as pd

here = Path(__file__).resolve().parent
root = here.parents[1]
out = root / "reports/retention"
orders = pd.read_csv(root / "dashboard/retention.csv")
orders["Quarter"] = pd.to_datetime(orders.month).dt.to_period("Q").astype(str)
orders["Category"] = orders.category.str.replace("_", " ").str.title()
orders["Wait"] = orders.speed.map(dict(zip(
    ["Up to 7d", "Over 7 to 14d", "Over 14 to 30d", "Over 30d"],
    ["Within 7 days", "Over 7 to 14 days", "Over 14 to 30 days", "Over 30 days"])))
orders["WaitOrder"] = orders.Wait.map({"Within 7 days":1,"Over 7 to 14 days":2,
                                       "Over 14 to 30 days":3,"Over 30 days":4})
orders["Promise"] = orders.delivery_group.replace({"Delivered by Promise":"By promise"})
orders["Route"] = orders.route
cohort = orders.groupby(["Quarter","Category","Wait","WaitOrder","Promise","Route"]).agg(
    Buyers=("late","size"), LateCount=("late","sum"), R30=("retained_30d","sum"),
    R60=("retained_60d","sum"), R90=("retained_90d","sum")).reset_index()
assert cohort[["Buyers","LateCount","R30","R60","R90"]].sum().tolist()==[70770,5100,400,641,806]
review = pd.read_csv(root/"data/processed/combined_analysis.csv")
ratings = review.groupby("satisfaction_group").retained_after_review_window.agg(["size","sum"]).reset_index()
ratings.columns = ["Rating","Eligible","Repeats"]
assert ratings.Eligible.sum()==70619 and ratings.Repeats.sum()==655
mix = pd.read_csv(out/"return_mix.csv")[["return_type","customers"]]
mix.columns = ["Basket","People"]
assert mix.People.sum()==784
sales = pd.read_csv(out/"sales_by_stage.csv")[["stage","orders","goods"]]
sales.columns = ["Stage","Orders","Goods"]
assert sales.Orders.sum()==94346 and round(sales.Goods.sum(),2)==12969584.06
plan = pd.read_csv(out/"scenarios.csv").merge(pd.read_csv(out/"power_plan.csv"),on="lift_pp")
plan = plan[["lift_pp","additional_buyers","additional_goods_BRL","max_total_cost_BRL","total"]]
plan.columns = ["Points","Increment","Merchandise","Budget","Assignments"]
plan["Lift"] = plan.Points.map(lambda x:f"+{x:.2f} pp")
assert len(plan)==4
tables = {"Cohort":cohort,"Reviews":ratings,"Baskets":mix,"Sales":sales,"Pilot":plan}
model_file = here/"Olist.SemanticModel/model.bim"
model = json.loads(model_file.read_text(encoding="utf-8"))
for table in model["model"]["tables"]:
    frame = tables[table["name"]]
    assert list(frame)==[c["name"] for c in table["columns"]] and not frame.isna().any().any()
    rows = frame.to_json(orient="values",double_precision=12).encode()
    payload = base64.b64encode(gzip.compress(rows,mtime=0)).decode()
    assert json.loads(gzip.decompress(base64.b64decode(payload)))==json.loads(rows)
    types = {"string":"type text","int64":"Int64.Type","double":"type number"}
    conversions = ", ".join('{"'+c["name"]+'", '+types[c["dataType"]]+'}' for c in table["columns"])
    table["partitions"][0]["source"]["expression"] = [
        "let",
        f'    Data = Json.Document(Binary.Decompress(Binary.FromText("{payload}", BinaryEncoding.Base64), Compression.GZip)),',
        '    Rows = Table.FromRows(Data, {'+", ".join(json.dumps(c) for c in frame.columns)+"}),",
        '    Typed = Table.TransformColumnTypes(Rows, {'+conversions+'}, "en-US")',
        "in","    Typed"]
model_file.write_text(json.dumps(model,indent=2)+"\n",encoding="utf-8")
