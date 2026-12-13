from datetime import datetime, timezone
from pathlib import Path
from calculator import calculate_final_price

PRODUCTS = [
    {"name": "Mechanical Keyboard", "price": 120.00, "discount": 20},
    {"name": "USB-C Hub", "price": 49.99, "discount": 15},
    {"name": "Noise-Canceling Headphones", "price": 249.50, "discount": 10},
    {"name": "4K Monitor", "price": 399.00, "discount": 150},
]


def build_site() -> None:
    rows = []
    for item in PRODUCTS:
        final_price = calculate_final_price(item["price"], item["discount"])
        rows.append(
            f"<tr>"
            f"<td>{item['name']}</td>"
            f"<td>${item['price']:.2f}</td>"
            f"<td>{item['discount']}%</td>"
            f"<td><strong>${final_price:.2f}</strong></td>"
            f"</tr>"
        )

    built_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Python CI/CD Price Catalog</title>
  <style>
    body {{ font-family: system-ui, sans-serif; max-width: 680px; margin: 3rem auto; padding: 1rem; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 1.5rem; }}
    th, td {{ border-bottom: 1px solid #ddd; padding: 0.75rem; text-align: left; }}
    th {{ background: #f5f5f5; }}
    .meta {{ color: #555; font-size: 0.9rem; }}
  </style>
</head>
<body>
  <h1>Store Price Catalog</h1>
  <p class="meta">Built automatically with Python + GitHub Actions at {built_at}</p>
  <table>
    <thead>
      <tr><th>Product</th><th>Original</th><th>Discount</th><th>Final Price</th></tr>
    </thead>
    <tbody>
      {"".join(rows)}
    </tbody>
  </table>
</body>
</html>
"""

    output_dir = Path("dist")
    output_dir.mkdir(exist_ok=True)
    (output_dir / "index.html").write_text(html, encoding="utf-8")
    print("Generated dist/index.html")


if __name__ == "__main__":
    build_site()
