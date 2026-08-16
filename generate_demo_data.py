"""Create deterministic 30-SKU / 90-day demo data for the application."""
from __future__ import annotations

import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)
out = Path(__file__).parent / "demo_data"
out.mkdir(exist_ok=True)
start = date(2026, 4, 1)

# sku, name, category, brand, price, cost, aisle, facings, width, inventory, reorder, daily velocity
products = [
 ("SKU001","Whole Milk 1 Gallon","Dairy","Valley Farms",3.99,2.35,"Dairy",3,2.5,36,18,12),("SKU002","Greek Yogurt Vanilla 4 Pack","Dairy","Valley Farms",5.99,2.95,"Dairy",4,2.8,85,14,10),("SKU003","Large Eggs 12 Count","Dairy","Happy Hen",3.79,2.18,"Dairy",4,2.8,45,18,9),("SKU004","Cheddar Cheese Block","Dairy","Creamery Co",4.99,2.7,"Dairy",2,1.8,30,10,4),("SKU005","Chocolate Milk","Dairy","Valley Farms",3.49,1.85,"Dairy",2,1.7,50,10,5),
 ("SKU006","Organic Bananas","Produce","Green Grove",.79,.49,"Produce",5,3.5,70,25,22),("SKU007","Hass Avocados","Produce","Green Grove",1.29,.78,"Produce",3,2.2,45,20,13),("SKU008","Roma Tomatoes","Produce","Green Grove",.89,.44,"Produce",3,2.2,80,20,8),("SKU009","Baby Spinach 5 oz","Produce","Green Grove",3.49,1.8,"Produce",2,1.5,22,16,7),("SKU010","Bagged Salad Kit","Produce","Garden Fresh",4.49,2.35,"Produce",2,1.5,25,12,6),
 ("SKU011","Multigrain Bread","Bakery","Golden Oven",3.49,1.72,"Aisle 2",4,2.7,32,12,10),("SKU012","Croissant 4 Pack","Bakery","Golden Oven",5.49,2.6,"Aisle 2",3,2.2,40,10,5),("SKU013","Blueberry Muffins 4 Pack","Bakery","Golden Oven",5.99,2.85,"Aisle 2",2,1.8,36,8,4),("SKU014","Sourdough Loaf","Bakery","Golden Oven",4.99,2.2,"Aisle 2",3,2.2,28,10,6),
 ("SKU015","Ground Coffee 12 oz","Grocery","Morning Peak",8.99,4.4,"Aisle 6",4,2.5,55,10,11),("SKU016","Tomato Basil Pasta Sauce","Grocery","Kitchen Craft",3.29,1.65,"Aisle 7",4,2.7,50,12,8),("SKU017","Spaghetti 16 oz","Grocery","Kitchen Craft",2.49,1.05,"Aisle 7",4,2.7,60,15,9),("SKU018","Macaroni & Cheese","Grocery","QuickBite",1.49,.68,"Aisle 7",3,2,72,16,10),("SKU019","Canned Tomato Soup","Grocery","Pantry Best",2.79,1.4,"Aisle 7",5,3,160,18,2),("SKU020","Premium Olive Oil","Grocery","Oliva",14.99,6.2,"Aisle 7",2,1.8,45,6,2),
 ("SKU021","Sparkling Water Lime 8 Pack","Beverages","ClearSpring",5.99,3.05,"Aisle 9",5,3.5,38,15,18),("SKU022","Cola 12 Pack","Beverages","PopWorks",8.49,4.1,"Aisle 9",4,2.8,42,14,13),("SKU023","Orange Juice 52 oz","Beverages","SunSip",4.79,2.55,"Aisle 9",3,2.2,30,14,7),("SKU024","Energy Drink","Beverages","Volt",2.99,1.25,"Aisle 9",2,1.5,35,10,6),("SKU025","Iced Tea 1 Gallon","Beverages","SunSip",3.99,1.95,"Aisle 9",3,2.2,48,12,7),
 ("SKU026","Frozen Pizza","Frozen","QuickBite",7.99,3.8,"Freezer 1",4,2.8,95,14,5),("SKU027","Vanilla Ice Cream","Frozen","Creamery Co",6.49,3.1,"Freezer 1",3,2.2,34,10,6),("SKU028","French Fries","Frozen","QuickBite",4.99,2.25,"Freezer 1",3,2.2,45,10,7),("SKU029","Paper Towels 6 Roll","Household","HomeCare",9.99,5.15,"Aisle 14",4,2.8,30,10,5),("SKU030","Laundry Detergent","Household","HomeCare",12.99,6.4,"Aisle 14",3,2.2,24,8,4),
]

def write(name, header, rows):
    with (out / name).open("w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

write("products.csv", ["sku","product_name","category","brand","selling_price","unit_cost"], [p[:6] for p in products])
write("shelf.csv", ["sku","aisle","shelf_number","shelf_position","number_of_facings","shelf_width"], [[p[0],p[6],1,i+1,p[7],p[8]] for i,p in enumerate(products)])
write("inventory.csv", ["date","sku","inventory_quantity","reorder_point","received_quantity","expiry_date"], [[start+timedelta(days=89),p[0],p[9],p[10],0,(start+timedelta(days=91+i%4)).isoformat() if p[2] in {"Dairy","Produce","Bakery"} else ""] for i,p in enumerate(products)])

rows=[]; txn=10000
for day in range(90):
    current=start+timedelta(days=day); boost=1.25 if current.weekday()>=5 else 1
    for p in products:
        base=p[11]*boost
        if p[0]=="SKU021": base*=1+day/120
        if p[0]=="SKU026": base*=1-day/180
        if p[0]=="SKU019": base*=.35
        qty=max(0,round(random.gauss(base,max(1,base*.18))))
        if p[0] in {"SKU024","SKU021"} and day%13 in {0,1}: qty=0
        if qty:
            txn+=1; discount=.10 if p[0] in {"SKU019","SKU026"} and day>60 else 0
            rows.append([current,f"TXN-{txn}",p[0],qty,p[4],discount,round(qty*p[4]*(1-discount),2)])
            if p[0]=="SKU017" and day%3==0: rows.append([current,f"TXN-{txn}","SKU016",1,3.29,0,3.29])
write("sales.csv", ["date","transaction_id","sku","quantity","selling_price","discount","revenue"], rows)
