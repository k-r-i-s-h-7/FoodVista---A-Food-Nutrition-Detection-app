"""
Example runner. Put this file NEXT TO the `estimation` folder (and next to
Food_detection.py, Spoon_detection.py, FoodAreap.py, SpoonLength.py), then:

    python run_example.py
"""

from estimation import FoodAreaPipeline

FOOD_MODEL_PATH = r"C:\Study\Major\Working\Pipeline\models\classif.pt"
UTENSIL_MODEL_PATH = r"C:\Study\Major\Working\Pipeline\models\spoon_model.pt"
SAM_MODEL_PATH = r"C:\Study\Major\Working\Pipeline\models\sam3.pt"
INGREDIENT_MODEL_PATH = r"C:\Study\Major\Working\Pipeline\models\ing_model.pt"
DEPTH_API_URL = "http://localhost:8000/predict-depth-map"

IMAGE_PATH = r"C:\Study\Major\Spoon\Tests\Test2.jpeg"


def print_results(output):
    print("\n========== FINAL RESULTS ==========")

    for item in output["foods"]:
        print(f"\nFood: {item['food_type']} (base_type={item['base_type']})")

        if item.get("geometry_skipped"):
            print(f"  Geometry: skipped ({item['geometry_skip_reason']})")
        elif "food_area_cm2" in item:
            print(f"  Area: {item['food_area_cm2']:.2f} cm²")
            print(f"  Volume: {item['volume_cm3']:.2f} cm³")

            if "density_used_g_cm3" in item:
                print(f"  Density: {item['density_used_g_cm3']:.4f} g/cm³")

        if "estimated_weight_g" in item:
            print(f"  Estimated serving weight: {item['estimated_weight_g']:.2f} g")

        if "nutrient_estimate" in item:
            print("  Total nutrients:")
            for nutrient, amount in item["nutrient_estimate"]["total_nutrients"].items():
                print(f"    {nutrient}: {amount}")

        if "estimation_error" in item:
            print(f"  Estimation warning: {item['estimation_error']}")

    if output.get("ingredient_summary"):
        print("\n========== INGREDIENT AREA BREAKDOWN ==========")

        for entry in output["ingredient_summary"]:
            print(f"\n{entry['food_type']}:")

            for ing in entry["ingredients"]:
                print(f"  {ing['ingredient']}: {ing['area_percentage']:.2f}%")

            print(f"  Unassigned area: {entry['unassigned_area_percentage']:.2f}%")
    else:
        print(
            "\nIngredient area analysis skipped "
            "(not requested, no geometry-measured foods, or no detections)."
        )


if __name__ == "__main__":
    pipeline = FoodAreaPipeline(
        food_model_path=FOOD_MODEL_PATH,
        utensil_model_path=UTENSIL_MODEL_PATH,
        sam_model_path=SAM_MODEL_PATH,
        depth_api_url=DEPTH_API_URL,
        food_confidence=0.50,
        utensil_confidence=0.25,
        ingredient_model_path=INGREDIENT_MODEL_PATH,
    )

    # Pass model=True to enable ingredient-aware nutrition.
    output = pipeline.estimate(IMAGE_PATH)
    print_results(output)
