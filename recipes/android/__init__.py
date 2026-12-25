from os.path import join

from pythonforandroid.recipes.android import AndroidRecipe as BaseAndroidRecipe


class AndroidRecipe(BaseAndroidRecipe):
    hostpython_prerequisites = ["Cython~=3.1.2"]
    extra_build_args = ["--no-isolation"]

    def get_recipe_dir(self):
        return join(self.ctx.root_dir, "recipes", self.name)


recipe = AndroidRecipe()
