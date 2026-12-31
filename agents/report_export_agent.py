
import json
from pathlib import Path
from datetime import datetime, timezone


BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"


def export_report(investigation_results, final_report):

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc).strftime(
        "%Y%m%d_%H%M%S"
    )

    report_data = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "project": "AI Cybersecurity Threat Investigation Agent",
        "final_analysis": final_report,
        "investigation_results": investigation_results
    }

    # Export JSON
    json_file = REPORTS_DIR / f"investigation_{timestamp}.json"

    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(report_data, file, indent=4, ensure_ascii=False)

    # Export TXT
    txt_file = REPORTS_DIR / f"investigation_{timestamp}.txt"

    with open(txt_file, "w", encoding="utf-8") as file:

        file.write("CYBERSECURITY INVESTIGATION REPORT\n")
        file.write("=" * 50 + "\n\n")

        file.write("FINAL ANALYSIS:\n")
        file.write(final_report)

        file.write("\n\nVERIFIED INVESTIGATION RESULTS:\n")
        file.write(json.dumps(
            investigation_results,
            indent=4,
            ensure_ascii=False
        ))

    return {
        "json_report": str(json_file),
        "text_report": str(txt_file)
    }
