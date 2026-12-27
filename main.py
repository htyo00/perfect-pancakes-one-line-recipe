# SPDX-License-Identifier: MIT
import os

LINE = (
    "Mix 1 cup flour to ¾ cup buttermilk (4:3), 2 tsp baking powder, ½ tsp soda, "
    "½ tsp salt, 1 egg, 2 tbsp brown butter; rest 10 min, medium-low pan, "
    "flip when bubbles pop and edges set, never press."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
