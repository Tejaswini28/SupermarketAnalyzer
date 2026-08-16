"""Conclusion-first supermarket operations analyst."""
from __future__ import annotations
import io, json, os
from itertools import combinations
from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config("Supermarket Analyzer", "🛒", layout="wide")
ROOT=Path(__file__).parent; DEMO=ROOT/"demo_data"
st.markdown("""<style>
#MainMenu,footer,header{visibility:hidden}
[data-testid="stAppViewContainer"],[data-testid="stAppViewContainer"] > .main,.stApp{background:#FAF8F5!important;color:#342B20!important}
[data-testid="stMain"],.block-container{background:#FAF8F5!important;color:#342B20!important}.block-container{max-width:1400px;padding:1.6rem 2.2rem}
[data-testid="stMain"] p,[data-testid="stMain"] span,[data-testid="stMain"] label,[data-testid="stMain"] h1,[data-testid="stMain"] h2,[data-testid="stMain"] h3,[data-testid="stMain"] div{color:#342B20}
[data-testid=stSidebar]{background:#F0ECE5!important}[data-testid=stSidebar] *{color:#342B20!important}
[data-testid="stTabs"] [role="tablist"]{background:#F0ECE5!important;border:1px solid #D5B98C;border-radius:10px;padding:4px;gap:4px}[data-testid="stTabs"] [role="tab"],[data-testid="stTabs"] [role="tab"] p{color:#5E4B38!important;background:transparent!important;font-weight:800!important;opacity:1!important}[data-testid="stTabs"] [role="tab"][aria-selected="true"],[data-testid="stTabs"] [role="tab"][aria-selected="true"] p{background:#FFFEFC!important;color:#8B6F47!important;border-radius:7px}
[data-testid="stMain"] .stButton button,[data-testid="stSidebar"] .stButton button{background:#8B6F47!important;color:#FFFFFF!important;border:1px solid #725735!important;font-weight:800!important}[data-testid="stMain"] .stButton button *,[data-testid="stSidebar"] .stButton button *{color:#FFFFFF!important}[data-testid="stMain"] .stButton button:hover,[data-testid="stSidebar"] .stButton button:hover{background:#725735!important;color:#FFFFFF!important}[data-testid="stExpander"] summary,[data-testid="stExpander"] summary *{background:#F0ECE5!important;color:#5E4B38!important;font-weight:800!important}[data-testid="stExpander"]{border-color:#D5B98C!important}
[data-testid="stTextInput"] input,[data-testid="stNumberInput"] input,[data-testid="stSelectbox"] div,[data-testid="stDateInput"] input{background:#FFFEFC!important;color:#342B20!important;border-color:#D5B98C!important}
.brand{font-size:1.4rem;font-weight:800;padding:.6rem 0 1.4rem}.hero{font-size:2rem;font-weight:800;margin:0;color:#342B20!important}.sub{color:#6D6256!important}.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:1rem 0}.kpi,.card{background:#FFFEFC;border:1px solid #E2D9CE;border-radius:13px;padding:1rem}.kpi span{color:#6D6256!important;font-size:.82rem}.kpi b{display:block;font-size:1.45rem;color:#342B20!important}.kpi small{color:#4E9464!important}.section{font-size:1.35rem;font-weight:800;margin:1.35rem 0 .1rem}.alert{background:#FFFEFC;border:1px solid #E2D9CE;border-left:5px solid #D99A2B;border-radius:10px;padding:.85rem 1rem;margin:.4rem 0}.urgent{border-left-color:#C95A5A}.good{border-left-color:#4E9464}.impact{color:#8B6F47!important;font-weight:800}@media(max-width:800px){.kpis{grid-template-columns:repeat(2,1fr)}}
</style>""",unsafe_allow_html=True)
st.markdown("""<style>
[data-testid="stSidebar"]{min-width:245px!important;padding-top:12px!important;border-right:1px solid #E0D8CE!important}.brand{font-size:20px!important;line-height:1.1!important;padding:16px 10px 20px!important}.nav-item{padding:10px 12px;margin:4px 0;border-radius:9px;font-weight:700;color:#5E4B38}.nav-item.active{background:#E9E1D7;color:#8B6F47}.nav-icon{display:inline-block;width:26px}.side-label{font-size:11px;letter-spacing:.09em;text-transform:uppercase;color:#8C7B68!important;margin:16px 10px 6px;font-weight:800}.header-control [data-testid="stSelectbox"]{margin-top:4px}.kpis{background:#FFFEFC;border:1px solid #E2D9CE;padding:10px;border-radius:14px;box-shadow:0 3px 12px rgba(70,48,25,.05)}.kpi{border:0!important;border-right:1px solid #EDE6DE!important;border-radius:0!important}.kpi:last-child{border-right:0!important}.alert{box-shadow:0 2px 8px rgba(70,48,25,.03)}[data-testid="stChatInput"]{border:1px solid #D5B98C;border-radius:12px;background:#FFFEFC}
.sidebar-spacer{height:calc(100vh - 455px);min-height:80px}
[data-testid="stSidebar"] .stButton button,[data-testid="stSidebar"] .stButton button *{background:#FFFEFC!important;color:#8B6F47!important;border-color:#D5B98C!important}[data-testid="stSidebar"] [data-testid="stRadio"] label{padding:8px 10px;border-radius:8px;margin:2px 0;font-weight:750}[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked){background:#E9E1D7}
[data-testid="stSidebar"] [data-baseweb="select"] > div,[data-testid="stSidebar"] [data-baseweb="select"] input,[data-testid="stSidebar"] [data-baseweb="select"] span{background:#FFFEFC!important;color:#5E4B38!important;border-color:#D5B98C!important}[data-baseweb="popover"],[role="listbox"]{background:#FFFEFC!important;color:#5E4B38!important}[role="option"],[role="option"] *{background:#FFFEFC!important;color:#5E4B38!important}
[data-testid="stMain"] button[kind="secondary"],[data-testid="stMain"] button[kind="secondary"] *{background:#FFFEFC!important;color:#8B6F47!important;border-color:#D5B98C!important}[data-testid="stSidebar"] [data-testid="stFileUploader"] section,[data-testid="stSidebar"] [data-testid="stFileUploader"] button{background:#FFFEFC!important;color:#8B6F47!important;border-color:#D5B98C!important}
[data-testid="stMain"] [data-testid="stVerticalBlockBorderWrapper"],[data-testid="stMain"] [data-testid="stExpander"],[data-testid="stMain"] [data-testid="stMetric"],[data-testid="stMain"] [data-testid="stDataFrame"],[data-testid="stSidebar"] [data-testid="stFileUploader"],[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"],[data-testid="stMain"] [data-baseweb="input"],[data-testid="stMain"] [data-baseweb="select"] > div{background:#FFFEFC!important;color:#342B20!important;border-color:#E2D9CE!important}[data-testid="stMain"] [data-baseweb="input"] *,[data-testid="stMain"] [data-baseweb="select"] *,[data-testid="stMain"] [data-testid="stDataFrame"] *{color:#342B20!important}
[data-testid="stMain"] [data-testid="stFileUploader"],[data-testid="stMain"] [data-testid="stFileUploaderDropzone"],[data-testid="stMain"] [data-testid="stFileUploader"] section,[data-testid="stMain"] [data-testid="stFileUploader"] button{background:#FFFEFC!important;color:#8B6F47!important;border-color:#D5B98C!important}
[data-testid="stMain"] [data-testid="stFileUploader"] [data-testid="stFileUploaderFile"],[data-testid="stMain"] [data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] *,[data-testid="stMain"] [data-testid="stFileUploader"] [data-testid="stFileUploaderFileName"],[data-testid="stMain"] [data-testid="stFileUploader"] [data-testid="stFileUploaderFileData"]{background:#FFFEFC!important;color:#342B20!important;border-color:#D5B98C!important}[data-testid="stMain"] [data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] button,[data-testid="stMain"] [data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] button *{background:#FFFEFC!important;color:#8B6F47!important;border-color:#D5B98C!important}[data-testid="stMain"] [data-testid="stFileUploader"] svg{fill:#8B6F47!important;color:#8B6F47!important}
[data-testid="stMain"] [data-baseweb="select"],[data-testid="stMain"] [data-baseweb="select"] *,[data-testid="stMain"] [data-baseweb="select"] input,[data-testid="stMain"] [role="combobox"],[data-testid="stMain"] [role="combobox"] *{background:#FFFEFC!important;color:#342B20!important;-webkit-text-fill-color:#342B20!important;opacity:1!important}[data-baseweb="popover"] [role="option"],[data-baseweb="popover"] [role="option"] *{background:#FFFEFC!important;color:#342B20!important;-webkit-text-fill-color:#342B20!important;opacity:1!important}
[data-testid="stMain"] .stButton button,[data-testid="stMain"] .stButton button *{background:#FFFEFC!important;color:#8B6F47!important;border-color:#D5B98C!important}[data-testid="stMain"] .stButton button[kind="primary"],[data-testid="stMain"] .stButton button[kind="primary"] *{background:#8B6F47!important;color:#FFFFFF!important;border-color:#725735!important}[data-testid="stChatMessage"],[data-testid="stChatMessage"] *,[data-testid="stChatInput"],[data-testid="stChatInput"] *,[data-testid="stChatInput"] textarea{background:#FFFEFC!important;color:#342B20!important;-webkit-text-fill-color:#342B20!important;border-color:#D5B98C!important}
[data-testid="stMain"] [data-testid^="stChat"],[data-testid="stMain"] [data-testid^="stChat"] > div,[data-testid="stMain"] [data-testid^="stChat"] [data-testid="stMarkdownContainer"],[data-testid="stMain"] [data-testid^="stChat"] [data-baseweb="input"],[data-testid="stMain"] [data-testid^="stChat"] textarea{background-color:#FFFEFC!important;background-image:none!important;color:#342B20!important;-webkit-text-fill-color:#342B20!important;border-color:#D5B98C!important;box-shadow:none!important}[data-testid="stMain"] [data-testid="stChatMessage"]{border:1px solid #E2D9CE!important;border-radius:12px!important;padding:.2rem .5rem!important}
[data-testid="stMain"] [data-testid="stBaseButton-secondary"],[data-testid="stMain"] [data-testid="stBaseButton-secondary"] *,[data-testid="stMain"] button[data-testid="stBaseButton-secondary"]{background:#FFFEFC!important;color:#8B6F47!important;-webkit-text-fill-color:#8B6F47!important;border:1px solid #D5B98C!important}
[data-testid="stMain"] button:not([kind="primary"]),[data-testid="stMain"] button:not([kind="primary"]) *{background-color:#FFFEFC!important;background-image:none!important;color:#8B6F47!important;-webkit-text-fill-color:#8B6F47!important;border-color:transparent!important;border-width:0!important;box-shadow:none!important;color-scheme:light!important}
[data-testid="stMain"] .stButton,[data-testid="stMain"] .stButton > div,[data-testid="stMain"] .stButton > div > div{background:#FFFEFC!important;border:0!important;box-shadow:none!important}
</style>""",unsafe_allow_html=True)

def cash(x): return f"${x:,.0f}"
def csv(f, needed):
 d=pd.read_csv(f);d.columns=d.columns.str.strip().str.lower().str.replace(" ","_",regex=False);m=needed-set(d.columns)
 if m: raise ValueError("Missing columns: "+", ".join(sorted(m)))
 return d
def load(files):
 products=csv(files[0],{"sku","product_name","category","brand","selling_price","unit_cost"});sales=csv(files[1],{"date","transaction_id","sku","quantity"});inventory=csv(files[2],{"date","sku","inventory_quantity","reorder_point"});shelf=csv(files[3],{"sku","aisle","number_of_facings","shelf_width"})
 for d in [products,sales,inventory,shelf]:d.sku=d.sku.astype(str)
 sales.date=pd.to_datetime(sales.date,errors="coerce");inventory.date=pd.to_datetime(inventory.date,errors="coerce")
 if sales.date.isna().any() or inventory.date.isna().any():raise ValueError("Date values must be valid.")
 for c in ["quantity","selling_price","discount","revenue"]:
  if c in sales:sales[c]=pd.to_numeric(sales[c],errors="coerce").fillna(0)
 for c in ["selling_price","unit_cost"]:products[c]=pd.to_numeric(products[c],errors="coerce").fillna(0)
 for c in ["inventory_quantity","reorder_point"]:inventory[c]=pd.to_numeric(inventory[c],errors="coerce").fillna(0)
 for c in ["number_of_facings","shelf_width"]:shelf[c]=pd.to_numeric(shelf[c],errors="coerce").fillna(0)
 if "expiry_date" in inventory:inventory.expiry_date=pd.to_datetime(inventory.expiry_date,errors="coerce")
 sales=sales.merge(products[["sku","selling_price","unit_cost"]],on="sku",how="left",suffixes=("","_master"));sales["price"]=sales["selling_price"]
 if "selling_price_master" in sales:sales["price"]=sales.price.fillna(sales.selling_price_master)
 if "discount" not in sales:sales["discount"]=0
 if "revenue" not in sales:sales["revenue"]=0
 sales["discount"]=sales.discount.clip(0,1);sales["net_sales"]=sales.revenue.where(sales.revenue>0,sales.quantity*sales.price*(1-sales.discount));sales["gross_profit"]=sales.net_sales-sales.quantity*sales.unit_cost
 return products,sales,inventory,shelf
def load_daily_history(file):
 """Map the supplied one-file daily product history into the app's four data tables."""
 d=csv(file,{"date","product_id","product_name","category","unit_cost","regular_price","actual_selling_price","units_sold","ending_inventory","shelf_id","shelf_facings"})
 for c in ["unit_cost","regular_price","actual_selling_price","units_sold","beginning_inventory","units_received","units_wasted","ending_inventory","shelf_facings","discount_pct"]:
  if c in d:d[c]=pd.to_numeric(d[c],errors="coerce").fillna(0)
 d.date=pd.to_datetime(d.date,errors="coerce")
 if d.date.isna().any():raise ValueError("Date values must be valid.")
 if "expiration_date" in d:d.expiration_date=pd.to_datetime(d.expiration_date,errors="coerce")
 d["sku"]=d.product_id.astype(str)
 products=d.sort_values("date").groupby("sku",as_index=False).tail(1)[["sku","product_name","category","unit_cost","regular_price"]].rename(columns={"regular_price":"selling_price"});products["brand"]="Not supplied"
 sales=d[["date","sku","units_sold","actual_selling_price","discount_pct"]].rename(columns={"units_sold":"quantity","actual_selling_price":"selling_price","discount_pct":"discount"});sales["transaction_id"]=d["transaction_id"].astype(str) if "transaction_id" in d else pd.NA;sales["has_transaction_id"]="transaction_id" in d;sales["discount"]=sales.discount/100;sales["revenue"]=sales.quantity*sales.selling_price*(1-sales.discount)
 inventory=d[["date","sku","ending_inventory"]].rename(columns={"ending_inventory":"inventory_quantity"});inventory["reorder_point"]=d.get("beginning_inventory",0)*.45;inventory["expiry_date"]=d.get("expiration_date",pd.NaT);inventory["units_wasted"]=d.get("units_wasted",0)
 shelf=d.sort_values("date").groupby("sku",as_index=False).tail(1)[["sku","shelf_id","shelf_facings"]].rename(columns={"shelf_id":"aisle","shelf_facings":"number_of_facings"});shelf["shelf_width"]=shelf.number_of_facings
 return load_from_frames(products,sales,inventory,shelf)
def load_from_frames(products,sales,inventory,shelf):
 sales=sales.merge(products[["sku","selling_price","unit_cost"]],on="sku",how="left",suffixes=("","_master"));sales["price"]=sales["selling_price"]
 if "selling_price_master" in sales:sales["price"]=sales.price.fillna(sales.selling_price_master)
 sales["discount"]=sales.get("discount",0);sales["revenue"]=sales.get("revenue",0);sales["net_sales"]=sales.revenue.where(sales.revenue>0,sales.quantity*sales.price*(1-sales.discount));sales["gross_profit"]=sales.net_sales-sales.quantity*sales.unit_cost
 return products,sales,inventory,shelf
def analyze(store,start,end):
 products,sales,inventory,shelf=store;sales=sales[sales.date.between(start,end)].copy();days=max((end-start).days+1,1);latest=inventory.sort_values("date").groupby("sku",as_index=False).tail(1)
 p=products.merge(latest,on="sku",how="left",suffixes=("","_inv")).merge(shelf,on="sku",how="left");agg=sales.groupby("sku",as_index=False).agg(units_sold=("quantity","sum"),sales=("net_sales","sum"),profit=("gross_profit","sum"));p=p.merge(agg,on="sku",how="left")
 for c in ["units_sold","sales","profit","inventory_quantity","reorder_point","number_of_facings","shelf_width"]:p[c]=p[c].fillna(0)
 p["daily_velocity"]=p.units_sold/days;p["days_supply"]=p.inventory_quantity/p.daily_velocity.replace(0,np.nan);p["inventory_value"]=p.inventory_quantity*p.unit_cost;p["margin_pct"]=p.profit/p.sales.replace(0,np.nan)*100;p["sales_per_facing"]=p.sales/p.number_of_facings.replace(0,np.nan);p["profit_per_facing"]=p.profit/p.number_of_facings.replace(0,np.nan);p["excess_units"]=(p.inventory_quantity-p.daily_velocity*45).clip(lower=0);p["overstock_value"]=p.excess_units*p.unit_cost;p["stockout_risk"]=p.days_supply.fillna(999)<7
 if "expiry_date" in p:p["expiry_days"]=(p.expiry_date-end).dt.days;p["expiry_value"]=(p.inventory_quantity-p.daily_velocity*p.expiry_days.clip(lower=0)).clip(lower=0)*p.unit_cost
 else:p["expiry_value"]=0
 p["status"]=np.select([p.expiry_value>0,p.stockout_risk,p.overstock_value>0,p.daily_velocity==0],["Expiry Risk","Stockout Risk","Overstocked","Slow Moving"],default="Healthy");p["recommended_action"]=np.select([p.expiry_value>0,p.stockout_risk,p.overstock_value>0],["Markdown this week","Order earlier / increase quantity","Reduce next order"],default="No action needed")
 return p,sales
def insights(p,sales):
 risks=[];opp=[];future=[];over=p[p.overstock_value>0];low=p[p.stockout_risk];exp=p[p.expiry_value>0]
 if len(over):risks.append(dict(title="You're losing money on inventory",short=f"{len(over)} products have {cash(over.overstock_value.sum())} tied up in excess stock.",why=f"{', '.join(over.product_name.head(5))} exceed 45 days of expected demand.",impact=over.overstock_value.sum(),action="Reduce next order quantities and promote slow movers.",skus=over.sku.tolist()))
 if len(low):
  missed=((low.daily_velocity*30-low.inventory_quantity).clip(lower=0)*low.selling_price).sum();risks.append(dict(title="Fast-selling products may run out",short=f"{len(low)} products have less than a week of supply.",why=f"{', '.join(low.product_name.head(5))} are selling consistently but have insufficient stock for the next seven days.",impact=missed,action="Reorder earlier or increase the reorder quantity.",skus=low.sku.tolist()))
 if len(exp):risks.append(dict(title="Products may expire before they sell",short=f"{len(exp)} products put {cash(exp.expiry_value.sum())} at risk.",why=f"{', '.join(exp.product_name.head(5))} are unlikely to sell through before their expiry date.",impact=exp.expiry_value.sum(),action="Markdown or promote these products this week.",skus=exp.sku.tolist()))
 inefficient=p[(p.number_of_facings>=3)&(p.sales_per_facing<p.sales_per_facing.median())]
 if len(inefficient):opp.append(dict(title="Shelf space opportunity",short=f"{len(inefficient)} products have below-average sales per facing.",why=f"{', '.join(inefficient.product_name.head(5))} use multiple facings but deliver below-median sales per facing.",impact=inefficient.profit.sum()*.15,action="Move one facing from a slow seller to a faster-selling product.",skus=inefficient.sku.tolist()))
 cutoff=sales.date.max()-pd.Timedelta(days=30);recent=sales[sales.date>cutoff].groupby("sku").net_sales.sum();prior=sales[sales.date<=cutoff].groupby("sku").net_sales.sum()/2
 momentum=pd.DataFrame({"recent":recent,"prior":prior}).fillna(0);declining=momentum[(momentum.prior>0)&(momentum.recent<momentum.prior*.75)]
 if len(declining):
  names=p.set_index("sku").product_name;listed=[names[x] for x in declining.index[:5] if x in names];risks.append(dict(title="Some products are losing momentum",short=f"{len(declining)} products are down more than 25% versus the prior month.",why=f"{', '.join(listed)} have materially lower recent sales while still using their current shelf space and inventory plan.",impact=(declining.prior-declining.recent).sum(),action="Review price, placement, and promotion before ordering more stock.",skus=declining.index.tolist()))
 low_margin=p[(p.sales>p.sales.median())&(p.margin_pct<p.margin_pct.quantile(.25))]
 if len(low_margin):risks.append(dict(title="High sales are not always high profit",short=f"{len(low_margin)} popular products have below-average margins.",why=f"{', '.join(low_margin.product_name.head(5))} sell well but return a lower margin than most products in the selected period.",impact=low_margin.sales.sum()*(p.margin_pct.median()-low_margin.margin_pct.mean())/100,action="Review discounts, price points, and supplier cost for these products.",skus=low_margin.sku.tolist()))
 pairs={};base={}
 for basket in sales.groupby("transaction_id").sku.apply(lambda x:sorted(set(x))):
  for x in basket:base[x]=base.get(x,0)+1
  for x in combinations(basket,2):pairs[x]=pairs.get(x,0)+1
 if pairs:
  pair,n=max(pairs.items(),key=lambda x:x[1]);by_sku=p.set_index("sku");names=by_sku.product_name
  if pair[0] in names and pair[1] in names:
   anchor,partner=pair;confidence=n/max(base.get(anchor,1),1)*100
   # Use the item with the most inventory pressure as the bundle item to move.
   if by_sku.loc[anchor,"excess_units"]+by_sku.loc[anchor,"expiry_value"] < by_sku.loc[partner,"excess_units"]+by_sku.loc[partner,"expiry_value"]:anchor,partner=partner,anchor
   regular=float(by_sku.loc[anchor,"selling_price"]+by_sku.loc[partner,"selling_price"]);bundle=regular*.92;move=max(4,min(int(round(by_sku.loc[anchor,"excess_units"])),16));move=move if move else max(4,min(n,16))
   pressure="excess units" if by_sku.loc[anchor,"excess_units"]>0 else "units at expiry risk"
   pressure_units=int(round(by_sku.loc[anchor,"excess_units"] if by_sku.loc[anchor,"excess_units"]>0 else by_sku.loc[anchor,"inventory_quantity"]))
   opp.append(dict(title=f"Bundle opportunity: {names[anchor]} + {names[partner]}",short=f"Bought together in {confidence:.0f}% of {names[anchor]} baskets; {names[anchor]} has {pressure_units} {pressure}.",why=f"They appeared together in {n} baskets. Pairing them turns a proven basket relationship into a way to move inventory sooner.",impact=move*float(by_sku.loc[anchor,"unit_cost"]),action=f"Test a bundle: ${regular:,.2f} → ${bundle:,.2f}. Aim to move {move}–{min(move+4,20)} additional units.",skus=[anchor,partner]))
 growing=momentum[(momentum.prior>0)&(momentum.recent>momentum.prior*1.25)]
 if len(growing):
  names=p.set_index("sku").product_name;best_sku=growing.sort_values("recent",ascending=False).index[0];best=names[best_sku];opp.append(dict(title=f"Support the growth of {best}",detail="Recent sales are more than 25% above the previous month. Protect availability and test an extra facing.",impact=growing.recent.sum()-growing.prior.sum(),action="Protect availability and test one additional shelf facing.",skus=[best_sku]))
 hi=p.sort_values("sales_per_facing",ascending=False).iloc[0];lo=p.sort_values("sales_per_facing").iloc[0];opp.append(dict(title=f"Give {hi.product_name} more shelf space",detail=f"It earns {cash(hi.sales_per_facing)} per facing versus {cash(lo.sales_per_facing)} for {lo.product_name}.",impact=max(hi.profit_per_facing-lo.profit_per_facing,0)*4,action=f"Test moving one facing from {lo.product_name} to {hi.product_name}.",skus=[hi.sku,lo.sku]))
 daily=sales.groupby("date").quantity.sum();weekend=daily[daily.index.dayofweek>=5];weekday=daily[daily.index.dayofweek<5]
 if len(weekend) and len(weekday) and weekday.mean()>0:
  up=(weekend.mean()/weekday.mean()-1)*100
  if up>0:future.append(dict(title=f"Weekend demand may increase {up:.0f}%",detail="Stock top food and beverage products before the weekend.",impact=0))
 if len(over):future.append(dict(title="Excess inventory risk is increasing",detail=f"At current demand, {cash(over.overstock_value.sum())} may remain tied up in slow stock next month.",impact=over.overstock_value.sum()))
 if len(low):future.append(dict(title="Watch fast-selling shelves daily",detail=f"{len(low)} SKUs are already within seven days of running out.",impact=0))
 return risks,opp,future
def ask(question,context):
 try:key=st.secrets.get("GROQ_API_KEY") or os.getenv("GROQ_API_KEY")
 except Exception:key=os.getenv("GROQ_API_KEY")
 if not key:raise RuntimeError("Add GROQ_API_KEY to Streamlit secrets for AI chat.")
 from groq import Groq
 r=Groq(api_key=key).chat.completions.create(model="llama-3.3-70b-versatile",temperature=.2,messages=[{"role":"system","content":"You are a concise supermarket analyst. Use only supplied facts. State impact and action."},{"role":"user","content":context+"\nQuestion: "+question}]);return r.choices[0].message.content
def local_answer(question,risks,opportunities,forecasts):
 """Useful deterministic response when Groq is not configured."""
 q=question.lower();pool=[]
 if any(term in q for term in ["order less","overstock","inventory"]):pool=[x for x in risks if "inventory" in x["title"].lower()]
 elif any(term in q for term in ["stockout","run out","reorder"]):pool=[x for x in risks if "run out" in x["title"].lower()]
 elif any(term in q for term in ["promote","promotion","expire","waste"]):pool=[x for x in risks if "expire" in x["title"].lower()]
 elif any(term in q for term in ["bundle","opportunity","grow"]):pool=opportunities
 pool=pool or risks[:2] or opportunities[:2] or forecasts[:1]
 if not pool:return "I couldn't find a material issue in the selected period. Try uploading more history or selecting a longer analysis range."
 lines=["**Based on the selected data:**"]
 for item in pool[:2]:
  impact=cash(item.get("impact",0)) if item.get("impact",0) else "Monitor closely"
  lines.append(f"- **{item['title']}** — {item.get('short',item.get('detail',''))} Impact: {impact}. **Action:** {item.get('action','Review this finding.')}")
 return "\n".join(lines)
def supporting_products(item,p):
 title=item["title"] if isinstance(item,dict) else item
 if isinstance(item,dict) and item.get("skus"):
  return p[p.sku.isin(item["skus"])],["product_name","category","selling_price","inventory_quantity","excess_units","expiry_value"]
 if "inventory" in title.lower(): return p[p.overstock_value>0].sort_values("overstock_value",ascending=False),["product_name","category","inventory_quantity","days_supply","overstock_value"]
 if "run out" in title.lower(): return p[p.stockout_risk].sort_values("days_supply"),["product_name","category","daily_velocity","inventory_quantity","days_supply","reorder_point"]
 if "expire" in title.lower(): return p[p.expiry_value>0].sort_values("expiry_value",ascending=False),["product_name","category","expiry_date","inventory_quantity","expiry_value"]
 if "shelf" in title.lower(): return p.sort_values("sales_per_facing").head(8),["product_name","aisle","number_of_facings","sales_per_facing","profit_per_facing"]
 if "margin" in title.lower(): return p.sort_values("margin_pct").head(8),["product_name","sales","margin_pct","profit"]
 return p.sort_values("daily_velocity").head(8),["product_name","category","daily_velocity","sales"]

if "manager" not in st.session_state:st.session_state.manager="Store Manager"
if "analysis_period" not in st.session_state:st.session_state.analysis_period="Last 30 days"
def remember_upload():
 uploaded=st.session_state.get("daily_history")
 if uploaded is not None:
  st.session_state.uploaded_csv=uploaded.getvalue();st.session_state.uploaded_filename=uploaded.name
with st.sidebar:
 st.markdown('<div class="brand">🕵️ Supermarket<br>Analyzer</div>',unsafe_allow_html=True)
 st.markdown('<div class="side-label">Workspace</div>',unsafe_allow_html=True)
 page=st.radio("Workspace",["⬆️ Upload Data","📊 Dashboard","🤖 AI Insights"],key="page",label_visibility="collapsed")
 st.markdown('<div class="sidebar-spacer"></div>',unsafe_allow_html=True)
 st.divider()
 with st.expander("⚙ Settings"):
  st.text_input("Store manager name",key="manager")
 st.caption("Help")
if page=="⬆️ Upload Data":
 st.markdown('<h1 class="hero">Upload store data</h1><p class="sub">Upload one CSV covering any period. Preview it before you load it into the dashboard.</p>',unsafe_allow_html=True)
 daily_file=st.file_uploader("Store-data CSV",type="csv",key="daily_history",on_change=remember_upload)
 load_period=st.selectbox("Analysis time range",["Last 7 days","Last 30 days","All uploaded data"],index=["Last 7 days","Last 30 days","All uploaded data"].index(st.session_state.get("active_period","Last 30 days")),key="active_period")
 uploaded_bytes=st.session_state.get("uploaded_csv")
 if uploaded_bytes is not None:
  st.caption(f"Saved upload: {st.session_state.get('uploaded_filename','store-data.csv')}")
  try:
   preview=pd.read_csv(io.BytesIO(uploaded_bytes))
   st.markdown('<div class="section">Data preview</div><div class="sub">Review the first 25 rows and detected columns before loading.</div>',unsafe_allow_html=True)
   a,b,c=st.columns(3);a.metric("Rows",f"{len(preview):,}");b.metric("Columns",len(preview.columns));c.metric("Date range",f"{preview['Date'].min()} – {preview['Date'].max()}" if "Date" in preview.columns else "Date column not found")
   st.dataframe(preview.head(25),use_container_width=True,hide_index=True)
  except Exception as e:st.error(f"Could not preview this CSV: {e}")
 if st.button("Load Data",type="primary"):
  if uploaded_bytes is None:st.error("Upload a store-data CSV before loading data.")
  else:
   try:
    st.session_state.store=load_daily_history(io.BytesIO(uploaded_bytes));st.session_state.updated=pd.Timestamp.now();st.success("Data loaded. Open Dashboard in the sidebar to view your analysis.")
   except ValueError as e:st.error(str(e))
 st.stop()
if "store" not in st.session_state:
 st.markdown('<h1 class="hero">Hello.</h1><p class="sub">Upload your store-data CSV—whether it covers a day, week, month, or longer—and I’ll turn it into your next actions.</p>',unsafe_allow_html=True)
 st.info("Open Upload Data in the sidebar, preview your CSV, choose an analysis period, then select Load Data.")
 st.stop()

store=st.session_state.store;mn=store[1].date.min().date();mx=store[1].date.max().date();head=st.columns([2.1,.95]);head[0].markdown(f'<h1 class="hero">Hello, {st.session_state.manager}! 👋</h1><p class="sub">Here\'s what needs your attention today.</p>',unsafe_allow_html=True)
load_period=head[1].selectbox("Analysis time range",["Last 7 days","Last 30 days","All uploaded data"],index=["Last 7 days","Last 30 days","All uploaded data"].index(st.session_state.get("active_period","Last 30 days")),key="active_period");period=load_period;shown_start={"Last 7 days":max(pd.Timestamp(mn),pd.Timestamp(mx)-pd.Timedelta(days=6)),"Last 30 days":max(pd.Timestamp(mn),pd.Timestamp(mx)-pd.Timedelta(days=29)),"All uploaded data":pd.Timestamp(mn)}[period]
head[1].markdown(f'<div class="card" style="padding:.55rem .75rem;text-align:center">📅 {shown_start:%b %d} – {mx.strftime("%b %d")}</div>',unsafe_allow_html=True);chosen=None
end=pd.Timestamp(mx)
if period=="Last 7 days": start=end-pd.Timedelta(days=6)
elif period=="Last 30 days": start=end-pd.Timedelta(days=29)
elif period=="Custom range" and chosen and len(chosen)==2:
 start,end=pd.Timestamp(chosen[0]),pd.Timestamp(chosen[1])
else: start=pd.Timestamp(mn)
start=max(start,pd.Timestamp(mn))
p,sales=analyze(store,start,end);risks,opp,future=insights(p,sales)
if page=="🤖 AI Insights":
 st.markdown('<h1 class="hero">AI Insights</h1><p class="sub">Ask a question about the store. The AI explains the analysis using your selected data period.</p>',unsafe_allow_html=True)
 st.markdown('<div class="section">Ask about your store</div>',unsafe_allow_html=True)
 freeform_question=st.text_input("Ask about your store",placeholder="For example: Why are dairy sales down?",label_visibility="collapsed")
 ask_clicked=st.button("Ask AI",type="primary")
 st.caption("Or choose a suggested question")
 suggested=st.columns(3);questions=["Why are we at risk of stockouts?","Which products should I order less of?","What should I promote this week?"]
 selected_question=None
 for col,question in zip(suggested,questions):
  if col.button(question,key=f"suggest-{question}",use_container_width=True):selected_question=question
 if "ai_messages" not in st.session_state:st.session_state.ai_messages=[]
 for message_index,message in enumerate(st.session_state.ai_messages):
  if message["role"]=="assistant" and message["content"].startswith("AI chat needs a Groq API key"):
   previous=st.session_state.ai_messages[message_index-1] if message_index else None
  if previous and previous["role"]=="user":message["content"]=local_answer(previous["content"],risks,opp,future)+"\n\n*This is a data-backed fallback. Add `GROQ_API_KEY` to enable Groq explanations.*"
  with st.chat_message(message["role"]):st.write(message["content"])
 question=freeform_question.strip() if ask_clicked and freeform_question.strip() else selected_question
 if question:
  st.session_state.ai_messages.append({"role":"user","content":question})
  with st.chat_message("user"):st.write(question)
  context=json.dumps({"selected_period":f"{start:%Y-%m-%d} to {end:%Y-%m-%d}","sales":round(float(sales.net_sales.sum()),2),"gross_profit":round(float(sales.gross_profit.sum()),2),"risks":risks,"opportunities":opp,"coming_up":future},default=str)
  with st.chat_message("assistant"):
   try:answer=ask(question,context)
   except RuntimeError:answer=local_answer(question,risks,opp,future)+"\n\n*This is a data-backed fallback. Add `GROQ_API_KEY` to enable Groq explanations.*"
   except Exception:answer=local_answer(question,risks,opp,future)+"\n\n*The Groq service is unavailable, so this answer uses the app’s calculated findings.*"
   st.write(answer)
  st.session_state.ai_messages.append({"role":"assistant","content":answer})
 st.stop()
if page=="📊 Dashboard":
 st.caption(f"Data updated: {st.session_state.updated:%b %d, %Y %I:%M %p} · {start:%b %d} – {end:%b %d}");sales_total=sales.net_sales.sum();profit=sales.gross_profit.sum();has_transactions=bool("has_transaction_id" in sales and sales.has_transaction_id.any());transaction_count=int(sales.transaction_id.nunique()) if has_transactions else None;basket_value=sales_total/transaction_count if transaction_count else None
 st.markdown(f'<div class="kpis"><div class="kpi"><span>💳 Total Sales</span><b>{cash(sales_total)}</b><small>How much you sold</small></div><div class="kpi"><span>💰 Gross Profit</span><b>{cash(profit)}</b><small>After product costs</small></div><div class="kpi"><span>🛒 Transactions</span><b>{transaction_count if transaction_count is not None else "N/A"}</b><small>{"Customer purchases" if has_transactions else "Transaction_ID required"}</small></div><div class="kpi"><span>🧺 Avg basket value</span><b>{cash(basket_value) if basket_value is not None else "N/A"}</b><small>{"Value per customer purchase" if has_transactions else "Transaction_ID required"}</small></div></div>',unsafe_allow_html=True)
 main_col, summary_rail=st.columns([2.15,.85],gap="large")
 best_category=p.groupby("category").sales.sum().idxmax();fastest=p.sort_values("daily_velocity",ascending=False).iloc[0].product_name;slowest=p.sort_values("daily_velocity").iloc[0].product_name;highest_margin=p.sort_values("margin_pct",ascending=False).iloc[0].product_name;at_risk=p.sort_values("expiry_value",ascending=False).iloc[0].product_name
 best_category_sales=p.groupby("category").sales.sum().max();fastest_velocity=p.daily_velocity.max();slowest_velocity=p.daily_velocity.min();highest_margin_value=p.margin_pct.max();at_risk_value=p.expiry_value.max()
 summary_rail.markdown(f'<div class="card"><b>Selected period summary</b><p class="sub">{start:%b %d} – {end:%b %d}</p><hr><b>🏆 Best-selling category</b><br>{best_category} · {cash(best_category_sales)}<hr><b>⚡ Fastest-selling product</b><br>{fastest} · {fastest_velocity:.1f} units/day<hr><b>↓ Slowest-moving product</b><br>{slowest} · {slowest_velocity:.1f} units/day<hr><b>✦ Highest-margin product</b><br>{highest_margin} · {highest_margin_value:.1f}% margin<hr><b>⚠ Most at-risk SKU</b><br>{at_risk} · {cash(at_risk_value)} at risk</div>',unsafe_allow_html=True)
 with main_col:
  for title,sub,items,klass,limit in [("Pay Attention","Money you could lose without action: expiry, stockouts, excess inventory, waste, or margin pressure.",risks,"urgent",3),("Opportunities","Money you could gain by acting: bundles, stronger shelf allocation, demand growth, and promotions.",opp,"good",2)]:
   st.markdown(f'<div class="section">{title}</div><div class="sub">{sub}</div>',unsafe_allow_html=True)
   for i,x in enumerate(items[:limit]):
    c,d=st.columns([.85,.15]);c.markdown(f'<div class="alert {klass}"><b>{x["title"]}</b><br><span class="sub">{x.get("short",x.get("detail"))}</span><br><span class="impact">{cash(x.get("impact",0)) if x.get("impact",0) else "Action opportunity"}</span></div>',unsafe_allow_html=True)
    if d.button("Why?",key=f"{title}{i}"):st.session_state[f"why{title}{i}"]=not st.session_state.get(f"why{title}{i}",False)
    if st.session_state.get(f"why{title}{i}"):
     action_text=x.get('action','Test the recommendation and measure results.').replace('$',r'\$')
     st.info(f"Why it matters: {x.get('why',x.get('detail'))}\n\nRecommended action: {action_text}")
     detail,cols=supporting_products(x,p);st.dataframe(detail[cols].head(8).style.format({"selling_price":"${:,.2f}","sales":"${:,.0f}","profit":"${:,.0f}","overstock_value":"${:,.0f}","expiry_value":"${:,.0f}","days_supply":"{:.1f}","daily_velocity":"{:.1f}","sales_per_facing":"${:,.0f}","profit_per_facing":"${:,.0f}"}),use_container_width=True,hide_index=True)
   if len(items)>limit:
    with st.expander(f"View all {len(items)} findings"):
     for j,x in enumerate(items):
      c,d=st.columns([.85,.15]);c.markdown(f'<div class="alert {klass}"><b>{x["title"]}</b><br><span class="sub">{x.get("short",x.get("detail"))}</span><br><span class="impact">{cash(x.get("impact",0)) if x.get("impact",0) else "Action opportunity"}</span></div>',unsafe_allow_html=True)
      if d.button("Why?",key=f"all-{title}{j}"):st.session_state[f"why-all-{title}{j}"]=not st.session_state.get(f"why-all-{title}{j}",False)
      if st.session_state.get(f"why-all-{title}{j}"):
       action_text=x.get('action','Test the recommendation and measure results.').replace('$',r'\$')
       st.info(f"Why it matters: {x.get('why',x.get('detail'))}\n\nRecommended action: {action_text}")
       detail,cols=supporting_products(x,p);st.dataframe(detail[cols].head(8).style.format({"selling_price":"${:,.2f}","sales":"${:,.0f}","profit":"${:,.0f}","overstock_value":"${:,.0f}","expiry_value":"${:,.0f}","days_supply":"{:.1f}","daily_velocity":"{:.1f}","sales_per_facing":"${:,.0f}","profit_per_facing":"${:,.0f}"}),use_container_width=True,hide_index=True)
  st.markdown('<div class="section">Coming Up</div><div class="sub">What to watch based on current trends.</div>',unsafe_allow_html=True)
  for i,x in enumerate(future[:2]):
   c,d=st.columns([.85,.15]);c.markdown(f'<div class="alert"><b>{x["title"]}</b><br><span class="sub">{x.get("detail")}</span></div>',unsafe_allow_html=True)
   if d.button("Details",key=f"future{i}"):st.session_state[f"future_detail{i}"]=not st.session_state.get(f"future_detail{i}",False)
   if st.session_state.get(f"future_detail{i}"):
    daily=sales.groupby("date",as_index=False).net_sales.sum().rename(columns={"net_sales":"Daily sales"})
    if "Weekend demand" in x["title"]:
     weekday=daily.assign(Day=daily.date.dt.day_name()).groupby("Day",as_index=False)["Daily sales"].mean();order=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"];weekday["Day"]=pd.Categorical(weekday.Day,order,ordered=True);weekday=weekday.sort_values("Day")
     fig=px.bar(weekday,x="Day",y="Daily sales",title="Average sales by day of week",color_discrete_sequence=["#8B6F47"]);fig.update_layout(yaxis_title="Average sales ($)",xaxis_title="",showlegend=False,margin=dict(l=10,r=10,t=45,b=10),height=280)
     st.plotly_chart(fig,use_container_width=True);st.caption("This compares average sales for each weekday in your selected analysis period.")
    elif "Excess inventory" in x["title"]:
     over=p[p.overstock_value>0];horizons=[0,7,14,30];projection=pd.DataFrame({"Days from now":horizons,"Projected inventory value":[((over.inventory_quantity-over.daily_velocity*d).clip(lower=0)*over.unit_cost).sum() for d in horizons]})
     fig=px.line(projection,x="Days from now",y="Projected inventory value",title="Projected value remaining in excess-stock products",markers=True,color_discrete_sequence=["#D99A2B"]);fig.update_layout(yaxis_title="Inventory value ($)",xaxis_title="Days from today",showlegend=False,margin=dict(l=10,r=10,t=45,b=10),height=280);fig.update_traces(hovertemplate="Day %{x}<br>$%{y:,.0f}<extra></extra>")
     st.plotly_chart(fig,use_container_width=True);st.caption("This estimates how much value remains in products already flagged as excess, assuming recent sales velocity continues.")
    else:
     all_low=p[p.stockout_risk].sort_values("days_supply");low=all_low.head(8).copy();low["Label"]=low.product_name.str.slice(0,28)
     fig=px.bar(low,x="days_supply",y="Label",orientation="h",title="Days of supply for products at stockout risk",color="days_supply",color_continuous_scale=["#C95A5A","#D99A2B"],range_color=[0,7]);fig.update_layout(xaxis_title="Days of supply remaining",yaxis_title="",coloraxis_showscale=False,margin=dict(l=10,r=10,t=45,b=10),height=280);fig.update_yaxes(autorange="reversed")
     st.plotly_chart(fig,use_container_width=True);st.caption(f"Showing the {len(low)} most urgent of {len(all_low)} at-risk SKUs. Products below 7 days of supply are likely to need a reorder soon.")
     if len(all_low)>len(low):
      with st.expander(f"View all {len(all_low)} at-risk SKUs"):
       st.dataframe(all_low[["product_name","category","inventory_quantity","daily_velocity","days_supply","reorder_point"]].style.format({"daily_velocity":"{:.1f}","days_supply":"{:.1f}"}),use_container_width=True,hide_index=True)
    st.info("This is directional guidance based on the selected period, not a guarantee.")
if page=="🔎 Insights":
 st.markdown('<div class="section">Everything the analysis found</div><div class="sub">Investigate every risk, opportunity, and forecast.</div>',unsafe_allow_html=True);f1,f2,f3=st.columns(3);typ=f1.selectbox("Finding type",["All","Risks","Opportunities","Forecasts"]);minimum=f2.number_input("Minimum financial impact",min_value=0,value=0,step=100);severity=f3.selectbox("Severity",["All","High","Medium"]);groups={"Risks":risks,"Opportunities":opp,"Forecasts":future};shown=sum(groups.values(),[]) if typ=="All" else groups[typ];shown=[x for x in shown if x.get("impact",0)>=minimum];st.metric("Potential value at risk",cash(sum(x.get("impact",0) for x in risks)))
 for x in shown:
  with st.expander(x["title"]):st.write("**What happened:**",x.get("short",x.get("detail")));st.write("**Why it matters:**",x.get("why",x.get("detail")));st.write("**Estimated impact:**",cash(x.get("impact",0)));st.write("**Recommended action:**",x.get("action","Test and measure this action."));st.button("Mark as reviewed",key="review-"+x["title"])
if page=="📦 Products & Inventory":
 st.markdown('<div class="section">Product & inventory actions</div><div class="sub">Find every product that needs an ordering, markdown, or monitoring decision.</div>',unsafe_allow_html=True);query=st.text_input("Search SKU or product");view=p[p.product_name.str.contains(query,case=False,na=False)|p.sku.str.contains(query,case=False,na=False)] if query else p;status=st.multiselect("Inventory status",sorted(p.status.unique()));view=view[view.status.isin(status)] if status else view
 cols=["sku","product_name","category","brand","selling_price","unit_cost","margin_pct","units_sold","sales","inventory_quantity","days_supply","daily_velocity","reorder_point","expiry_date","status","recommended_action"];st.dataframe(view[cols].sort_values("sales",ascending=False).style.format({"selling_price":"${:.2f}","unit_cost":"${:.2f}","margin_pct":"{:.1f}%","sales":"${:,.2f}","days_supply":"{:.1f}","daily_velocity":"{:.1f}"}),use_container_width=True,hide_index=True)
 name=st.selectbox("View product analysis",p.product_name);r=p[p.product_name==name].iloc[0];a,b,c,d=st.columns(4);a.metric("Sales",cash(r.sales));b.metric("Gross profit",cash(r.profit));c.metric("Days of supply",f"{r.days_supply:.1f}" if pd.notna(r.days_supply) else "N/A");d.metric("Current stock",f"{r.inventory_quantity:,.0f}");st.info(f"**AI summary:** {r.product_name} sells {r.daily_velocity:.1f} units/day. {r.recommended_action}.")
 st.markdown('<div class="section">Category performance</div>',unsafe_allow_html=True);category=p.groupby("category",as_index=False).agg(sales=("sales","sum"),profit=("profit","sum"),inventory_value=("inventory_value","sum"),average_margin=("margin_pct","mean"),top_product=("product_name","first"));st.dataframe(category.style.format({"sales":"${:,.0f}","profit":"${:,.0f}","inventory_value":"${:,.0f}","average_margin":"{:.1f}%"}),use_container_width=True,hide_index=True)
if page=="🧱 Shelf & Space":
 st.markdown('<div class="section">Shelf & space</div><div class="sub">Put limited shelf space behind products that earn it.</div>',unsafe_allow_html=True);p["recommended_facings"]=np.where(p.sales_per_facing>p.sales_per_facing.quantile(.75),p.number_of_facings+1,np.where(p.sales_per_facing<p.sales_per_facing.quantile(.25),(p.number_of_facings-1).clip(lower=1),p.number_of_facings));p["shelf_recommendation"]=np.where(p.recommended_facings>p.number_of_facings,"Add one facing",np.where(p.recommended_facings<p.number_of_facings,"Reduce one facing","Keep current space"));p["shelf_opportunity_score"]=(100*(p.sales_per_facing.rank(pct=True)*.55+p.profit_per_facing.rank(pct=True)*.30+p.stockout_risk.astype(int)*.15)).round().astype(int);a,b=st.columns([1.1,.9]);a.plotly_chart(px.scatter(p,x="number_of_facings",y="sales_per_facing",size="profit",color="category",hover_name="product_name",title="Sales earned per shelf facing"),use_container_width=True);b.markdown('<div class="card"><b>Shelf Opportunity Score</b><p class="sub">Higher scores deserve more attention and potentially more space.</p></div>',unsafe_allow_html=True);b.dataframe(p[["product_name","shelf_opportunity_score","shelf_recommendation"]].sort_values("shelf_opportunity_score",ascending=False).head(8),use_container_width=True,hide_index=True)
 st.markdown('<div class="section">Lightweight shelf map</div>',unsafe_allow_html=True);aisle=st.selectbox("Shelf / aisle",sorted(p.aisle.dropna().unique()));map_data=p[p.aisle==aisle].sort_values("sales_per_facing",ascending=False);st.write(" · ".join([f"**{x.product_name}** × {int(x.number_of_facings)}" for _,x in map_data.iterrows()]));cols=["product_name","category","aisle","number_of_facings","shelf_width","sales","profit","sales_per_facing","profit_per_facing","recommended_facings","shelf_opportunity_score","shelf_recommendation"];st.dataframe(p[cols].sort_values("sales_per_facing",ascending=False).style.format({"sales":"${:,.0f}","profit":"${:,.0f}","sales_per_facing":"${:,.0f}","profit_per_facing":"${:,.0f}"}),use_container_width=True,hide_index=True)
