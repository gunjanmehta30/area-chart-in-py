# # # # # # import matplotlib.pyplot as plt

# # # # # # months = ["Jan", "Feb", "Mar", "Apr", "May"]
# # # # # # sales = [100, 150, 120, 180, 220]

# # # # # # plt.plot(months, sales)
# # # # # # plt.fill_between(months, sales, alpha=0.3)

# # # # # # plt.xlabel("Month")
# # # # # # plt.ylabel("Sales")
# # # # # # plt.title("Monthly Sales")

# # # # # # plt.show()
# # # # # import matplotlib.pyplot as plt

# # # # # months = ["Jan", "Feb", "Mar", "Apr"]
# # # # # sales = [100, 150, 120, 200]

# # # # # plt.fill_between(
# # # # #     months,
# # # # #     sales,
# # # # #     0
# # # # # )

# # # # # plt.plot(months, sales)

# # # # # plt.show()
# # # # import pandas as pd
# # # # import matplotlib.pyplot as plt

# # # # df = pd.DataFrame({
# # # #     "Sales": [100, 150, 120, 200]
# # # # }, index=["Jan", "Feb", "Mar", "Apr"])

# # # # df.plot(
# # # #     kind="area"
# # # # )

# # # # plt.title("Monthly Sales")

# # # # plt.show()
# # # import pandas as pd
# # # import matplotlib.pyplot as plt

# # # df = pd.DataFrame({
# # #     "Product A": [100, 150, 180, 220],
# # #     "Product B": [80, 120, 150, 170],
# # #     "Product C": [50, 70, 100, 130]
# # # }, index=["Jan", "Feb", "Mar", "Apr"])

# # # df.plot.area()

# # # plt.title("Product Sales")
# # # plt.xlabel("Month")
# # # plt.ylabel("Sales")

# # # plt.show()
# # import seaborn as sns
# # import matplotlib.pyplot as plt

# # months = ["Jan", "Feb", "Mar", "Apr"]
# # sales = [100, 150, 120, 200]

# # sns.lineplot(
# #     x=months,
# #     y=sales
# # )

# # plt.fill_between(
# #     months,
# #     sales,
# #     alpha=0.3
# # )

# # plt.show()
# import plotly.express as px

# df = {
#     "Month": ["Jan", "Feb", "Mar", "Apr"],
#     "Sales": [100, 150, 120, 200]
# }

# fig = px.area(
#     df,
#     x="Month",
#     y="Sales",
#     title="Monthly Sales"
# )

# fig.show()
import plotly.express as px

df = {
    "Month": ["Jan", "Feb", "Mar", "Apr"] * 3,
    "Sales": [
        100, 150, 180, 220,
        80, 120, 150, 170,
        50, 70, 100, 130
    ],
    "Product": [
        "A", "A", "A", "A",
        "B", "B", "B", "B",
        "C", "C", "C", "C"
    ]
}

fig = px.area(
    df,
    x="Month",
    y="Sales",
    color="Product",
    title="Product Sales"
)

fig.show()