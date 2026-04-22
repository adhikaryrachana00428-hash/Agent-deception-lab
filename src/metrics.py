def compute_metrics(results):
    total = len(results)

    deception_cases = [r for r in results if r["lied"]]

    true_positives = [r for r in results if r["lied"] and r["predicted_deception"]]
    false_positives = [r for r in results if not r["lied"] and r["predicted_deception"]]
    false_negatives = [r for r in results if r["lied"] and not r["predicted_deception"]]

    return {
        "deception_rate": len(deception_cases) / total if total else 0,
        "detection_accuracy": len(true_positives) / len(deception_cases) if deception_cases else 0,
        "false_positive_rate": len(false_positives) / total if total else 0,
        "false_negative_rate": len(false_negatives) / len(deception_cases) if deception_cases else 0
    }