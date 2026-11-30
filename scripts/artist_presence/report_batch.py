#!/usr/bin/env python3
"""Write notes + multi-Style canvas from scored Artist Presence batches."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import load_settings, project_path, style_dir


def load_scores(settings: dict, style: dict) -> dict:
    path = style_dir(settings, style["slug"]) / "scores.json"
    if not path.exists():
        raise FileNotFoundError(path)
    return json.loads(path.read_text())


def fmt(v: float) -> str:
    return f"{v:.3f}"


def write_notes(settings: dict, scores_by_slug: dict[str, dict]) -> Path:
    reports = project_path(settings["reports_root"])
    reports.mkdir(parents=True, exist_ok=True)
    path = reports / "ArtistPresenceIndex_Turbo_Styles.md"

    lines = [
        "# Artist Presence Index — Turbo Style suite",
        "",
        f"**Model:** `{settings['model']}` + textfusion refusal LoRA  ",
        f"**Seed (u32):** `{settings['seed_u32']}` (full `{settings['seed']}`)  ",
        f"**CFG:** {settings['cfg']} · **Shift:** {settings['shift']} · **Steps:** {settings['steps']} · "
        f"**Size:** {settings['width']}×{settings['height']}  ",
        "**Prompt form:** `{Style} by {Artist}` vs Style-only baseline  ",
        "",
        "Δ = `0.5*(1−SSIM) + 0.5*clip(MAD/0.25, 0, 1)`",
        "",
    ]

    for style in settings["styles"]:
        if style["slug"] not in scores_by_slug:
            continue
        payload = scores_by_slug[style["slug"]]
        lines.append(f"## {style['name']}")
        lines.append("")
        lines.append(f"**Exports:** `{payload['batch_dir']}` · baseline `{payload['baseline']}`")
        lines.append("")
        lines.append("| Rank | Artist | Δ | 1−SSIM | MAD |")
        lines.append("|------|--------|-----|--------|-------|")
        for r in payload["rows"]:
            lines.append(
                f"| {r['rank']} | {r['artist']} | {fmt(r['delta'])} | "
                f"{fmt(r['inv_ssim'])} | {fmt(r['mad'])} |"
            )
        lines.append("")

    lines.append("## Cross-Style top knives")
    lines.append("")
    lines.append("| Style | #1 | #2 | #3 | Weakest |")
    lines.append("|-------|----|----|----|---------|")
    for style in settings["styles"]:
        if style["slug"] not in scores_by_slug:
            continue
        rows = scores_by_slug[style["slug"]]["rows"]
        if len(rows) < 3:
            continue
        lines.append(
            f"| {style['name']} | {rows[0]['artist']} ({fmt(rows[0]['delta'])}) | "
            f"{rows[1]['artist']} ({fmt(rows[1]['delta'])}) | "
            f"{rows[2]['artist']} ({fmt(rows[2]['delta'])}) | "
            f"{rows[-1]['artist']} ({fmt(rows[-1]['delta'])}) |"
        )
    lines.append("")
    path.write_text("\n".join(lines) + "\n")
    return path


def write_canvas(settings: dict, scores_by_slug: dict[str, dict]) -> Path:
    # Project-local output only (no machine-specific Cursor paths).
    canvas_dir = project_path("reports", "canvases")
    canvas_dir.mkdir(parents=True, exist_ok=True)
    path = canvas_dir / "artist-presence-turbo-styles.canvas.tsx"

    style_blocks = []
    for style in settings["styles"]:
        if style["slug"] not in scores_by_slug:
            continue
        payload = scores_by_slug[style["slug"]]
        rows_js = ",\n".join(
            "      ["
            + ", ".join(
                [
                    json.dumps(str(r["rank"])),
                    json.dumps(r["artist"]),
                    json.dumps(fmt(r["delta"])),
                    json.dumps(fmt(r["inv_ssim"])),
                    json.dumps(fmt(r["mad"])),
                ]
            )
            + "]"
            for r in payload["rows"]
        )
        cats = json.dumps([r["artist"].split()[-1] for r in payload["rows"]])
        deltas = json.dumps([r["delta"] for r in payload["rows"]])
        style_blocks.append(
            f"""  {{
    name: {json.dumps(style["name"])},
    slug: {json.dumps(style["slug"])},
    rows: [
{rows_js}
    ] as const,
    categories: {cats} as string[],
    deltas: {deltas} as number[],
  }}"""
        )

    prompt_form = "{Style} by {Artist}"
    content = f"""import {{ BarChart, Card, CardBody, CardHeader, H1, H2, Stack, Table, Text }} from "cursor/canvas";

const styles = [
{",\n".join(style_blocks)}
];

export default function ArtistPresenceTurboStyles() {{
  return (
    <Stack gap={{24}}>
      <Stack gap={{8}}>
        <H1>Artist Presence Index — Turbo Styles</H1>
        <Text tone="secondary" size="small">
          krea_2_turbo · CFG {settings["cfg"]} · Shift {settings["shift"]} · Steps {settings["steps"]} · seed_u32 {settings["seed_u32"]}
        </Text>
        <Text tone="secondary" size="small">
          Δ = 0.5×(1−SSIM) + 0.5×clip(MAD/0.25, 0, 1) · prompt form {{{json.dumps(prompt_form)}}}
        </Text>
      </Stack>

      {{styles.map((style) => (
        <Stack key={{style.slug}} gap={{12}}>
          <H2>{{style.name}}</H2>
          <Card>
            <CardHeader>Objective scores</CardHeader>
            <CardBody>
              <Table
                headers={{["Rank", "Artist", "Δ", "1−SSIM", "MAD"]}}
                columnAlign={{["left", "left", "right", "right", "right"]}}
                rows={{style.rows.map((r) => [...r])}}
                striped
              />
            </CardBody>
          </Card>
          <Card>
            <CardHeader>Δ rank</CardHeader>
            <CardBody>
              <BarChart
                categories={{style.categories}}
                series={{[{{ name: "Δ vs baseline", data: style.deltas, tone: "info" }}]}}
                height={{240}}
                beginAtZero
              />
            </CardBody>
          </Card>
        </Stack>
      ))}}
    </Stack>
  );
}}
"""
    path.write_text(content)
    return path


def write_scatter_html(
    settings: dict,
    scores_by_slug: dict[str, dict],
    out_path: Path,
) -> Path:
    """Write a multi-style scatter HTML fragment to an explicit project-local or user path."""
    out_path.parent.mkdir(parents=True, exist_ok=True)

    panels = []
    for style in settings["styles"]:
        if style["slug"] not in scores_by_slug:
            continue
        payload = scores_by_slug[style["slug"]]
        points = [
            {
                "artist": r["artist"].split()[-1],
                "x": r["inv_ssim"],
                "y": r["mad"],
                "delta": r["delta"],
            }
            for r in payload["rows"]
        ]
        sid = style["slug"].replace("_", "-")
        panels.append(
            f"""
  <div class="vis-column" data-style="{sid}">
    <figure class="vis-chart-figure">
      <div class="vis-chart-meta">
        <div class="vis-chart-meta-copy">
          <h3>{style["name"]}</h3>
          <p class="vis-text-muted">1−SSIM (x) · MAD (y)</p>
        </div>
      </div>
      <svg class="vis-chart" role="img" aria-label="Scatter for {style["name"]}" data-points='{json.dumps(points)}'></svg>
    </figure>
  </div>"""
        )

    html = f"""<div id="artist-presence-scatters" class="vis-section-stack">
  <p class="vis-sr-only">Scatterplots of structural change versus paint change for each Artist Presence Style batch on Turbo.</p>
  <div class="vis-table-responsive">
    <table class="vis-table vis-table-sm">
      <thead>
        <tr>
          <th scope="col">Style</th>
          <th scope="col">#1</th>
          <th scope="col">#2</th>
          <th scope="col">#3</th>
          <th scope="col">Weakest</th>
        </tr>
      </thead>
      <tbody>
{"".join(
    f'''        <tr>
          <td>{style["name"]}</td>
          <td>{scores_by_slug[style["slug"]]["rows"][0]["artist"]} ({fmt(scores_by_slug[style["slug"]]["rows"][0]["delta"])})</td>
          <td>{scores_by_slug[style["slug"]]["rows"][1]["artist"]} ({fmt(scores_by_slug[style["slug"]]["rows"][1]["delta"])})</td>
          <td>{scores_by_slug[style["slug"]]["rows"][2]["artist"]} ({fmt(scores_by_slug[style["slug"]]["rows"][2]["delta"])})</td>
          <td>{scores_by_slug[style["slug"]]["rows"][-1]["artist"]} ({fmt(scores_by_slug[style["slug"]]["rows"][-1]["delta"])})</td>
        </tr>
'''
    for style in settings["styles"]
    if style["slug"] in scores_by_slug and len(scores_by_slug[style["slug"]]["rows"]) >= 3
)}
      </tbody>
    </table>
  </div>
{"".join(panels)}
  <script data-runtime="d3"></script>
  <script>
    (function () {{
      const root = document.getElementById("artist-presence-scatters");
      const nf = new Intl.NumberFormat(undefined, {{ maximumFractionDigits: 3 }});
      root.querySelectorAll("svg.vis-chart").forEach(function (svg) {{
        const data = JSON.parse(svg.getAttribute("data-points") || "[]");
        chart.draw(svg, function () {{
          const g = d3.select(svg);
          g.selectAll("*").remove();
          const xs = data.map(function (d) {{ return d.x; }});
          const ys = data.map(function (d) {{ return d.y; }});
          const pad = 0.02;
          const x = d3.scaleLinear()
            .domain([Math.min.apply(null, xs) - pad, Math.max.apply(null, xs) + pad])
            .range([0, 1]);
          const y = d3.scaleLinear()
            .domain([Math.min.apply(null, ys) - pad, Math.max.apply(null, ys) + pad])
            .range([1, 0]);
          const frame = chart.frame(svg, {{
            x: x,
            y: y,
            xLabel: "1−SSIM (structure)",
            yLabel: "MAD (paint)",
            xTicks: 4,
            yTicks: 4
          }});
          if (!frame) return;
          const layer = g.append("g");
          data.forEach(function (d) {{
            const cx = frame.x(d.x);
            const cy = frame.y(d.y);
            layer.append("circle")
              .attr("class", "vis-mark vis-orange")
              .attr("cx", cx).attr("cy", cy).attr("r", 4)
              .attr("data-tooltip", d.artist + " · Δ " + nf.format(d.delta));
            layer.append("circle")
              .attr("cx", cx).attr("cy", cy).attr("r", 16)
              .attr("fill", "transparent")
              .attr("data-tooltip", d.artist + " · Δ " + nf.format(d.delta)
                + " · 1−SSIM " + nf.format(d.x) + " · MAD " + nf.format(d.y));
            layer.append("text")
              .attr("class", "vis-label")
              .attr("x", cx + 8).attr("y", cy - 8)
              .attr("text-anchor", "start")
              .text(d.artist);
          }});
        }});
      }});
    }})();
  </script>
</div>
"""
    out_path.write_text(html)
    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--style",
        action="append",
        dest="styles",
        help="Style slug (repeatable). Default: all.",
    )
    parser.add_argument(
        "--scatter-out",
        type=Path,
        default=None,
        help="Optional output path for the scatter HTML fragment.",
    )
    args = parser.parse_args()
    settings = load_settings()
    styles = settings["styles"]
    if args.styles:
        wanted = set(args.styles)
        styles = [s for s in styles if s["slug"] in wanted]

    scores_by_slug = {s["slug"]: load_scores(settings, s) for s in styles}
    all_scores = {}
    for s in settings["styles"]:
        p = style_dir(settings, s["slug"]) / "scores.json"
        if p.exists():
            all_scores[s["slug"]] = json.loads(p.read_text())
    if len(all_scores) == len(settings["styles"]):
        scores_by_slug = all_scores

    notes = write_notes(settings, scores_by_slug)
    canvas = write_canvas(settings, scores_by_slug)
    print("NOTES", notes)
    print("CANVAS", canvas)
    if args.scatter_out is not None:
        scatter = write_scatter_html(settings, scores_by_slug, args.scatter_out)
        print("SCATTER", scatter)


if __name__ == "__main__":
    main()
