
import json
import pandas as pd

DATASET_PATH = "data/laptops_cleaned.csv"
OUTPUT_PATH = "data/prepared_laptops.jsonl"


def clean_value(value):
    """Convert missing values into None."""
    if pd.isna(value):
        return None
    return value


def create_document(row):
    """Create clean, searchable text for one laptop."""

    processor = " ".join(
        str(row[field])
        for field in ["cpu_brand", "cpu_series", "cpu_model"]
        if pd.notna(row[field]) and str(row[field]).strip()
    )

    gpu = " ".join(
        str(row[field])
        for field in ["gpu_brand", "gpu_model"]
        if pd.notna(row[field]) and str(row[field]).strip()
    )

    specifications = [
        f"Brand: {row['brand']}",
        f"Model: {row['model']}",
        f"Category: {row['device_category']}",
        f"Price: Rs. {row['price']}",
        f"Rating: {row['rating']}",
        f"Processor: {processor}",
        f"CPU cores: {row['cpu_core_count']}",
        f"RAM: {row['ram_gb']} GB",
        f"Storage: {row['storage_gb']} GB",
        (
            f"Display: {row['display_size_inch']} inches, "
            f"{row['display_width_px']} x {row['display_height_px']} pixels"
        ),
        f"GPU: {gpu}" if gpu else None,
        f"GPU type: {row['gpu_type']}" if pd.notna(row['gpu_type']) else None,
        f"Operating system: {row['os_name']}",
        (
            f"Warranty: {row['warranty_years']} "
            f"{'year' if row['warranty_years'] == 1 else 'years'}"
        ),
    ]

    return ". ".join(
        value for value in specifications if value is not None
    )


def create_metadata(row):
    """Keep structured specifications for metadata filtering."""

    metadata_fields = [
        "brand",
        "device_category",
        "price",
        "rating",
        "cpu_brand",
        "cpu_family",
        "cpu_series",
        "cpu_model",
        "cpu_core_count",
        "cpu_thread_count",
        "ram_gb",
        "storage_gb",
        "display_width_px",
        "display_height_px",
        "display_size_inch",
        "gpu_brand",
        "gpu_series",
        "gpu_model",
        "gpu_vram_gb",
        "gpu_type",
        "os_name",
        "warranty_years",
    ]

    return {
        field: clean_value(row[field])
        for field in metadata_fields
    }


def main():
    df = pd.read_csv(DATASET_PATH)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        for _, row in df.iterrows():
            record = {
                "page_content": create_document(row),
                "metadata": create_metadata(row),
            }

            file.write(
                json.dumps(record, ensure_ascii=False) + "\n"
            )

    print(f"Total laptop documents created: {len(df)}")
    print(f"Output saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
