from os.path import join
from pythonforandroid.recipe import PyProjectRecipe


class SamplerateLedfxRecipe(PyProjectRecipe):

    version = 'v0.2.3'
    url = 'git+https://github.com/ledfx/python-samplerate-ledfx'

    depends = ['numpy']
    hostpython_prerequisites = ['cmake', 'setuptools-scm>=8']
    extra_build_args = ['--no-isolation']

    def get_recipe_env(self, arch, **kwargs):
        env = super().get_recipe_env(arch, **kwargs)
        python_include_dir = self.ctx.python_recipe.include_root(arch.arch)
        python_library = join(
            self.ctx.python_recipe.link_root(arch.arch),
            f"libpython{self.ctx.python_recipe.link_version}.so",
        )
        env['CMAKE_ARGS'] = ' '.join([
            env.get('CMAKE_ARGS', ''),
            '-DCMAKE_SYSTEM_NAME=Android',
            f'-DCMAKE_ANDROID_ARCH_ABI={arch.arch}',
            f'-DCMAKE_ANDROID_NDK={self.ctx.ndk_dir}',
            '-DPYBIND11_USE_CROSSCOMPILING=ON',
            '-DPYBIND11_FINDPYTHON=OFF',
            f'-DPYTHON_INCLUDE_DIR={python_include_dir}',
            f'-DPYTHON_INCLUDE_DIRS={python_include_dir}',
            f'-DPYTHON_LIBRARY={python_library}',
        ])
        return env


recipe = SamplerateLedfxRecipe()
