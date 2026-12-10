#!/usr/bin/env python3
"""Mottakskontroll for HD-spriteark mot uttrukne originalark.

Sjekker rute for rute at:
- alfa-omriss finnes og er rent avgrenset,
- HD-omrisset holder forventet skala mot originalen (advarsel > 6 %, feil > 12 %),
- storrelsesspredningen pa tvers av rutene er lav,
- omriss-overlapp (IoU) mot oppskalert original er minst min_iou (standard 0.65),
- fotfeste / bunnlinje ikke driver mellom ruter.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Kontroller et HD-spriteark mot originalt spriteark (rute for rute)."
    )
    parser.add_argument("--orig", required=True, help="Sti til originalt spriteark (PNG).")
    parser.add_argument("--hd", required=True, help="Sti til HD-spriteark (PNG med alfa).")
    parser.add_argument(
        "--cols",
        type=int,
        required=True,
        help="Antall kolonner i spritearket.",
    )
    parser.add_argument(
        "--rows",
        type=int,
        default=1,
        help="Antall rader i spritearket (standard: 1).",
    )
    parser.add_argument(
        "--scale",
        type=float,
        default=4.0,
        help="Forventet oppskalering fra original til HD (standard: 4.0).",
    )
    parser.add_argument(
        "--max-spread",
        type=float,
        default=0.06,
        help="Advarselsgrense for storrelsesavvik/spredning (standard: 0.06 = 6 %%).",
    )
    parser.add_argument(
        "--hard-spread",
        type=float,
        default=0.12,
        help="Feilgrense for storrelsesavvik (standard: 0.12 = 12 %%).",
    )
    parser.add_argument(
        "--min-iou",
        type=float,
        default=0.65,
        help="Minimum omriss-overlapp (IoU) mot oppskalert original (standard: 0.65).",
    )
    parser.add_argument(
        "--max-foot-drift",
        type=float,
        default=4.0,
        help="Maks tillatt fotfeste-avvik i HD-piksler mot original bunnlinje (standard: 4.0).",
    )
    return parser.parse_args(argv)


def _require_imaging():
    try:
        import numpy as np
        from PIL import Image
    except ImportError as exc:
        missing = exc.name or "pillow/numpy"
        print(
            f"FEIL: Mangler Python-avhengighet ({missing}). "
            "Installer i lokalt .venv med: pip install pillow numpy",
            file=sys.stderr,
        )
        raise SystemExit(2) from exc
    return np, Image


def _bbox_from_alpha(alpha_mask, np):
    ys, xs = np.nonzero(alpha_mask)
    if len(xs) == 0 or len(ys) == 0:
        return None
    return int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())


def _iou(mask_a, mask_b, np) -> float:
    inter = int(np.count_nonzero(mask_a & mask_b))
    union = int(np.count_nonzero(mask_a | mask_b))
    if union == 0:
        return 1.0
    return inter / union


def inspect_sheets(args: argparse.Namespace) -> int:
    np, Image = _require_imaging()

    orig_path = Path(args.orig)
    hd_path = Path(args.hd)
    if not orig_path.is_file():
        print(f"FEIL: Finner ikke originalark: {orig_path}", file=sys.stderr)
        return 2
    if not hd_path.is_file():
        print(f"FEIL: Finner ikke HD-ark: {hd_path}", file=sys.stderr)
        return 2

    orig_img = Image.open(orig_path).convert("RGBA")
    hd_img = Image.open(hd_path).convert("RGBA")

    if args.cols <= 0 or args.rows <= 0:
        print("FEIL: --cols og --rows ma vaere storre enn 0.", file=sys.stderr)
        return 2

    ow, oh = orig_img.size
    hw, hh = hd_img.size
    if ow % args.cols != 0 or oh % args.rows != 0:
        print(
            f"ADVARSEL: Originalstorrelse {ow}x{oh} er ikke delelig med {args.cols}x{args.rows}."
        )
    if hw % args.cols != 0 or hh % args.rows != 0:
        print(
            f"ADVARSEL: HD-storrelse {hw}x{hh} er ikke delelig med {args.cols}x{args.rows}."
        )

    ocw, och = ow // args.cols, oh // args.rows
    hcw, hch = hw // args.cols, hh // args.rows

    width_ratios: list[float] = []
    height_ratios: list[float] = []
    warnings = 0
    errors = 0

    for row in range(args.rows):
        for col in range(args.cols):
            idx = row * args.cols + col + 1
            o_cell = orig_img.crop((col * ocw, row * och, (col + 1) * ocw, (row + 1) * och))
            h_cell = hd_img.crop((col * hcw, row * hch, (col + 1) * hcw, (row + 1) * hch))

            o_arr = np.asarray(o_cell)
            h_arr = np.asarray(h_cell)
            o_mask = o_arr[..., 3] > 0
            h_mask = h_arr[..., 3] >= 128

            o_box = _bbox_from_alpha(o_mask, np)
            h_box = _bbox_from_alpha(h_mask, np)

            if o_box is None and h_box is None:
                print(f"Rute {idx:02d}: tom (OK)")
                continue
            if o_box is None or h_box is None:
                print(f"Rute {idx:02d}: FEIL - mangler innhold i ett av arkene")
                errors += 1
                continue

            o_w = o_box[2] - o_box[0] + 1
            o_h = o_box[3] - o_box[1] + 1
            h_w = h_box[2] - h_box[0] + 1
            h_h = h_box[3] - h_box[1] + 1

            w_ratio = h_w / (o_w * args.scale)
            h_ratio = h_h / (o_h * args.scale)
            width_ratios.append(w_ratio)
            height_ratios.append(h_ratio)

            o_up = o_cell.resize((hcw, hch), resample=Image.Resampling.NEAREST)
            o_up_mask = np.asarray(o_up)[..., 3] > 0
            iou = _iou(h_mask, o_up_mask, np)

            o_foot = (o_box[3] + 1) * (hch / och)
            h_foot = float(h_box[3] + 1)
            foot_drift = abs(h_foot - o_foot)

            status = "OK"
            if (
                abs(w_ratio - 1.0) > args.hard_spread
                or abs(h_ratio - 1.0) > args.hard_spread
                or iou < args.min_iou
                or foot_drift > args.max_foot_drift * 2.0
            ):
                status = "FEIL"
                errors += 1
            elif (
                abs(w_ratio - 1.0) > args.max_spread
                or abs(h_ratio - 1.0) > args.max_spread
                or foot_drift > args.max_foot_drift
            ):
                status = "ADVARSEL"
                warnings += 1

            print(
                f"Rute {idx:02d}: {status} | "
                f"w_ratio={w_ratio:.3f} h_ratio={h_ratio:.3f} | "
                f"IoU={iou:.3f} | fot_avvik={foot_drift:.1f}px"
            )

    if width_ratios:
        w_spread = max(width_ratios) - min(width_ratios)
        h_spread = max(height_ratios) - min(height_ratios)
        print(
            f"Sammendrag: breddespredning={w_spread:.3f}, "
            f"hoydespredning={h_spread:.3f}, "
            f"advarsler={warnings}, feil={errors}"
        )
        if w_spread > args.hard_spread or h_spread > args.hard_spread:
            print("FEIL: Storrelsesspredning mellom ruter overstiger hard grense.")
            errors += 1
        elif w_spread > args.max_spread or h_spread > args.max_spread:
            print("ADVARSEL: Storrelsesspredning mellom ruter overstiger advarselsgrense.")

    return 1 if errors > 0 else 0


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    return inspect_sheets(args)


if __name__ == "__main__":
    raise SystemExit(main())
