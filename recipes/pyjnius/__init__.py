from os.path import join

from pythonforandroid.recipes.pyjnius import PyjniusRecipe as BasePyjniusRecipe


class PyjniusRecipe(BasePyjniusRecipe):
    extra_build_args = ["--no-isolation"]

    def get_recipe_dir(self):
        return join(self.ctx.root_dir, "recipes", "pyjnius")


recipe = PyjniusRecipe()
