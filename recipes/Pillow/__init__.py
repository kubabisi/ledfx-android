from os.path import join

from pythonforandroid.recipes.Pillow import PillowRecipe as BasePillowRecipe


class PillowRecipe(BasePillowRecipe):
    extra_build_args = ["--no-isolation"]

    def get_recipe_dir(self):
        return join(self.ctx.root_dir, "recipes", "Pillow")


recipe = PillowRecipe()
