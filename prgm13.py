import plotly.express as px
data = {"Fruit":["apples","oranges","bananas","apples","oranges","bananas"],
        "Amount":[4,1,2,2,4,5],"City":["sf","sf","sf","montreal","montreal","montreal"]}
fig=px.bar(data,x="Fruit",y="Amount",color="City",barmode="group",title="fruit consumption by city")
fig.update_layout(template="plotly_dark")
fig.show()