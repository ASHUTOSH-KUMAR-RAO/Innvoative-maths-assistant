# utils/export.py
# Handles exporting chat history and analysis results to files

import os
import csv
import json
from datetime import datetime
from typing import List, Dict
import pandas as pd


EXPORT_DIR = "./exports"


def export_chat_to_txt(chat_history: List[Dict], filename: str = None) -> str:
    """
    Export chat history to a plain text file.
    Returns the path to the saved file.
    """
    os.makedirs(EXPORT_DIR, exist_ok=True)
    filename = filename or f"chat_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    file_path = os.path.join(EXPORT_DIR, filename)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write("=" * 60 + "\n")
        f.write("  Maths & Data Search Assistant — Chat Export\n")
        f.write(f"  Exported: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")

        for msg in chat_history:
            role = "You" if msg["role"] == "user" else "Assistant"
            f.write(f"[{role}]\n{msg['content']}\n\n")

    print(f"[INFO] Chat exported to: {file_path}")
    return file_path


def export_chat_to_json(chat_history: List[Dict], filename: str = None) -> str:
    """Export chat history to a JSON file."""
    os.makedirs(EXPORT_DIR, exist_ok=True)
    filename = filename or f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    file_path = os.path.join(EXPORT_DIR, filename)

    export_data = {
        "exported_at": datetime.now().isoformat(),
        "total_messages": len(chat_history),
        "messages": chat_history,
    }

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(export_data, f, indent=2, ensure_ascii=False)

    return file_path


def export_dataframe_to_csv(df: pd.DataFrame, filename: str = None) -> str:
    """Export a Pandas DataFrame to CSV file."""
    os.makedirs(EXPORT_DIR, exist_ok=True)
    filename = filename or f"data_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    file_path = os.path.join(EXPORT_DIR, filename)
    df.to_csv(file_path, index=False)
    print(f"[INFO] DataFrame exported to: {file_path}")
    return file_path
