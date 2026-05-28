from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List

app = FastAPI()

# CORS対応（フロントから呼び出すため）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# レシピデータ
recipes = [
    {
        "name": "親子丼",
        "time": 20,
        "ingredients": ["鶏肉", "卵", "玉ねぎ"],
        "steps": [
            "玉ねぎを切る",
            "鶏肉を焼く",
            "玉ねぎを加えて煮る",
            "卵でとじる",
            "ご飯にのせる"
        ]
    },
    {
        "name": "オムレツ",
        "time": 10,
        "ingredients": ["卵", "チーズ"],
        "steps": [
            "卵を溶く",
            "フライパンで焼く",
            "チーズを入れる",
            "包む"
        ]
    }
]

@app.get("/")
def root():
    return {"message": "Recipe API is running!"}


@app.get("/recommend")
def recommend(
    max_time: int,
    available_ingredients: List[str] = Query(...)
):
    result = []

    for recipe in recipes:
        if recipe["time"] <= max_time:

            # 材料一致度
            match_count = len(set(recipe["ingredients"]) & set(available_ingredients))
            match_score = match_count / len(recipe["ingredients"])

            # 時間スコア
            time_score = 1 - (recipe["time"] / max_time)

            # シンプルさ
            simplicity_score = 1 / len(recipe["ingredients"])

            # 総合スコア
            total_score = (
                match_score * 0.5 +
                time_score * 0.3 +
                simplicity_score * 0.2
            )

            # ✨ ここの縦のライン（スペース12個）を上の行と完全に揃えます
            result.append({
                "name": recipe["name"],
                "score": total_score,
                "ingredients": recipe["ingredients"],
                "steps": recipe["steps"]
            })

    # ループが終わったあと
    result = sorted(result, key=lambda x: x["score"], reverse=True)

    return result
