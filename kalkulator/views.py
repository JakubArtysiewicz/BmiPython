import plotly.graph_objects as go
from django.shortcuts import render


def home(request):
    result = 0
    chart = None
    category = ""

    if request.method == 'POST':
        weight = float(request.POST['weight'])
        height = float(request.POST['height'])

        if weight > 0 and height > 0:
            result = weight / (height / 100) ** 2

            if result < 18.5:
                category = "Niedowaga"
            elif result < 25:
                category = "Prawidłowa masa ciała"
            elif result < 30:
                category = "Nadwaga"
            elif result < 35:
                category = "Otyłość I stopnia"
            elif result < 40:
                category = "Otyłość II stopnia"
            else:
                category = "Otyłość III stopnia"

            fig = go.Figure()

            colors = [
                (0, 18.5, "#3498db"),
                (18.5, 25, "#2ecc71"),
                (25, 30, "#f1c40f"),
                (30, 35, "#e67e22"),
                (35, 40, "#e74c3c"),
                (40, 45, "#922b21"),
            ]

            for start, end, color in colors:
                fig.add_trace(
                    go.Bar(
                        x=[end - start],
                        base=[start],
                        y=["BMI"],
                        orientation="h",
                        marker_color=color,
                        hoverinfo="skip",
                        showlegend=False,
                    )
                )

            fig.add_vline(x=min(result, 45), line_color="#222", line_width=3)

            fig.update_layout(
                barmode="overlay",
                height=110,
                margin=dict(l=5, r=5, t=10, b=25),
                xaxis=dict(
                    range=[0, 45],
                    showticklabels=True,
                    showgrid=False,
                    zeroline=False,
                    title=None,
                ),
                yaxis=dict(visible=False, fixedrange=True),
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
            )

            chart = fig.to_html(
                full_html=False,
                include_plotlyjs="cdn",
                config={"displayModeBar": False, "staticPlot": True},
            )

    return render(
        request,
        "calculator.html",
        {"result": result, "category": category, "chart": chart},
    )
