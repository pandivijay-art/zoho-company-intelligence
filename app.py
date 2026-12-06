import os
import json
from flask import Flask, render_template, request
from database import get_table_data, get_database_snapshot

app = Flask(__name__)

PAGES = {
    "home": "Home",
    "company": "Company Overview",
    "products": "Products & Services",
    "leadership": "Leadership Intelligence",
    "locations": "Location Intelligence",
    "network": "Company Network",
    "analytics": "Data Analytics",
    "quality": "Data Quality",
    "about": "About the Project",
}


def safe_text(value):
    if value is None:
        return ""
    return str(value)


def find_column(rows, candidates):
    if not rows:
        return None

    columns = list(rows[0].keys())
    lookup = {str(c).lower(): c for c in columns}

    for candidate in candidates:
        if candidate.lower() in lookup:
            return lookup[candidate.lower()]

    for column in columns:
        if any(candidate.lower() in str(column).lower() for candidate in candidates):
            return column

    return None


def status_value(row):
    for key in row:
        if "verification_status" in str(key).lower() or str(key).lower() == "status":
            return safe_text(row.get(key)) or "Not specified"

    return "Not specified"


def load_all():
    names = [
        "company",
        "leadership",
        "products",
        "locations",
        "missing_data",
        "ai_summary"
    ]

    data = {}
    errors = []

    for name in names:
        try:
            data[name] = get_table_data(name)
        except Exception as exc:
            data[name] = []
            errors.append(f"{name}: {exc}")

    try:
        counts = get_database_snapshot()
    except Exception as exc:
        counts = {
            name: len(data.get(name, []))
            for name in names
        }
        errors.append(f"Database summary: {exc}")

    return data, counts, errors


def company_record(rows):
    return rows[0] if rows else {}


def build_chart_data(rows, column_candidates):
    column = find_column(rows, column_candidates)

    if not column:
        return {
            "labels": [],
            "values": []
        }

    counts = {}

    for row in rows:
        label = safe_text(row.get(column)).strip() or "Not specified"
        counts[label] = counts.get(label, 0) + 1

    ordered = sorted(
        counts.items(),
        key=lambda item: item[1],
        reverse=True
    )[:12]

    return {
        "labels": [x[0] for x in ordered],
        "values": [x[1] for x in ordered]
    }


@app.route("/")
def home():
    return render_page("home")


@app.route("/<page>")
def page_route(page):
    if page not in PAGES:
        return render_template("404.html"), 404

    return render_page(page)


def render_page(page):
    data, counts, errors = load_all()

    company = company_record(data["company"])

    return render_template(
        "page.html",
        page=page,
        page_title=PAGES[page],
        pages=PAGES,
        data=data,
        counts=counts,
        company=company,
        errors=errors,

        product_chart=build_chart_data(
            data["products"],
            ["Verification_Status"]
        ),

        leadership_chart=build_chart_data(
            data["leadership"],
            ["Designation"]
        ),

        location_chart=build_chart_data(
            data["locations"],
            ["Location_Text", "Location"]
        ),

        status_chart={
            "products": build_chart_data(
                data["products"],
                ["Verification_Status"]
            ),

            "leadership": build_chart_data(
                data["leadership"],
                ["Verification_Status"]
            ),

            "locations": build_chart_data(
                data["locations"],
                ["Verification_Status"]
            ),
        },

        search=request.args.get("q", "").strip()
    )


@app.template_filter("pretty")
def pretty(value):
    return safe_text(value).replace("_", " ").strip()


@app.template_filter("is_url")
def is_url(value):
    value = safe_text(value).lower()

    return value.startswith("https://") or value.startswith("http://")


@app.template_filter("json_data")
def json_data(value):
    return json.dumps(value, default=str)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", "5000")),
        debug=False
    )
