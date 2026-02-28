from flask import Flask, render_template, request
import pandas as pd
import plotly.express as px

app = Flask(__name__)

df = pd.read_csv("dataset/tech_employment_2000_2025.csv")

@app.route("/", methods=["GET", "POST"])
def index():
    companies = df["company"].unique()
    selected_company = request.form.get("company")

    graph_html = None
    graph2 = None
    graph3 = None

    if selected_company:
        company_df = df[df["company"] == selected_company]
        company_df = company_df.sort_values("year")

        fig1 = px.line(
            company_df,
            x="year",
            y="employees_end",
            title=selected_company + " Employee Trend",
            markers=True
        )

        graph_html = fig1.to_html(full_html=False)

        df_melted = company_df.melt(
            id_vars="year",
            value_vars=["new_hires", "layoffs"],
            var_name="Type",
            value_name="Count"
        )

        fig2 = px.bar(
            df_melted,
            x="year",
            y="Count",
            color="Type",
            barmode="group",
            title="Hiring vs Layoffs"
        )

        graph2 = fig2.to_html(full_html=False)

        fig3 = px.line(
            company_df,
            x="year",
            y="net_change",
            title="Net Growth",
            markers=True
        )

        graph3 = fig3.to_html(full_html=False)

    return render_template("index.html", companies=companies, graph_html=graph_html, graph2=graph2, graph3=graph3)

if __name__ == "__main__":
    app.run(debug=True)