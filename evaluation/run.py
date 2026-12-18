"""Independent challenge for frozen choices, without importing either optimizer."""
from pathlib import Path
from itertools import product
from math import atan, cos, exp, pi, sqrt, sin
import argparse
import hashlib
import json

HERE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def chassis(design, case, points):
    """Solve by imposing unit body displacement and working down to the road."""
    k, c = design
    m, kt, (f, height), mu = case
    w = 2*pi*f
    wheel = 1 - m*w*w / complex(k, c*w)
    road = wheel - (m + 42*wheel)*w*w/kt
    x = height / (1000*road)
    change = -(m + 42*wheel)*w*w*x
    static = 9.81*(m+42)
    if abs(change) >= static or abs((1-wheel)*x) > .06:
        return None
    shortfall = 0
    for i in range(points):
        phase = 2*pi*i/points
        load = static + change.real*cos(phase) - change.imag*sin(phase)
        limit = mu*(3500/load)**.1
        grip = load*limit*(2/pi)*atan(.6*pi/limit)
        shortfall += max(0, .65-grip/static)
    return (abs(x)*w*w/2 + abs(change)/static)/sqrt(2) + 6*shortfall/points


def cooling(flow, case):
    """Closed-form first-order balance on each of four constant input intervals."""
    inlet, duty, contact, multiplier = case
    capacitance_rate = flow*2090
    ua = 140*contact*(flow/.08)**.6
    transfer = capacitance_rate*(1-exp(-ua/capacitance_rate))
    memory = exp(-240*transfer/13500)
    rise = peak = 0
    for q in duty:
        rise = memory*rise + (1-memory)*q*multiplier/transfer
        peak = max(peak, rise)
    return inlet + peak <= 45 and .1*peak <= 5, inlet + peak


def evaluate():
    protocol = HERE / "protocol.json"
    cfg = json.loads(protocol.read_bytes())
    inputs = {}
    for location, expected in cfg["inputs"].items():
        path = HERE.parents[1] / location
        if digest(path) != expected:
            raise ValueError(f"Unmatched upstream result {location}")
        inputs[path.parts[-5] if "followup" in location else path.parts[-4]] = json.loads(path.read_bytes())
    suspension = inputs["suspension-dynamics"]["summary"]
    thermal = inputs["vehicle-thermal-systems"]["summary"]
    s, t = cfg["suspension"], cfg["cooling"]
    rides = list(product(s["mass_kg"], s["tyre_N_m"], s["Hz_mm"], s["mu"]))
    trips = list(product(t["inlet_C"], t["W"], t["contact"], t["multiplier"]))
    results = {"protocol_sha256": digest(protocol), "code_sha256": digest(Path(__file__)),
               "suspension": {}, "cooling": {}, "phase_refinement": 0}
    for arm in s["arms"]:
        design = suspension[arm]["design"]
        rows = [chassis(design, x, 480) for x in rides]
        for x, y in zip(rides, rows):
            if y is not None:
                gap = abs(chassis(design, x, 120) - y)
                results["phase_refinement"] = max(results["phase_refinement"], gap)
        roads = 0 if arm == "benchmark" else 8 if arm.startswith("dense") else 3
        results["suspension"][arm] = {
            "design": design, "training_score_slots": 16*4*roads*(24 if "ensemble" in arm else 1),
            "cases": len(rows), "failed": rows.count(None),
            "worst": max(x for x in rows if x is not None), "scores": rows}
    if results["phase_refinement"] > .001:
        raise ArithmeticError("phase resolution")
    for arm in ("nominal", "robust"):
        if thermal[arm+"_path"] != "parallel":
            raise ValueError("the parallel-channel solution is inapplicable")
        flow = thermal[arm+"_kg_s"]
        rows = [cooling(flow, x) for x in trips]
        results["cooling"][arm] = {
            "flow": flow, "training_score_slots": 12 if arm == "nominal" else 24,
            "cases": len(rows), "failed": sum(not ok for ok, _ in rows),
            "worst_C": max(v for _, v in rows),
            "pump_kJ_unit_restriction": 12000*(flow/.08)**2*flow*.96/550,
            "temperatures_C": [v for _, v in rows]}
    return results


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    mutually_exclusive = args.add_mutually_exclusive_group(required=True)
    mutually_exclusive.add_argument("--capture", action="store_true")
    mutually_exclusive.add_argument("--verify", action="store_true")
    mode = args.parse_args()
    result = evaluate()
    data = json.dumps(result, indent=2, allow_nan=False, sort_keys=True) + "\n"
    target = HERE / "result.json"
    if mode.capture:
        with target.open("x") as f:
            f.write(data)
    elif data.encode() != target.read_bytes():
        raise ValueError("independent result mismatch")
    for study in ("suspension", "cooling"):
        for arm, row in result[study].items():
            print(arm, {k: v for k, v in row.items() if not isinstance(v, list)})
