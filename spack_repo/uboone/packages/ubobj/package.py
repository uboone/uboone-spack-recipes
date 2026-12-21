import sys, os
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *
from spack_repo.fnal_art.packages.fnal_github_package.package import *

class Ubobj(CMakePackage, FnalGithubPackage):
    """MicroBooNE event data object definitions."""

    homepage = "https://github.com/uboone/ubobj"
    url = "https://github.com/uboone/ubobj/archive/refs/tags/v10_16_00.tar.gz"
    git = "https://github.com/uboone/ubobj.git"

    license("Apache-2.0")

    version("develop", branch="develop")
    version("11.01.00", sha256="484b6018a6ed6eb3c8a1a079f3f041f83cf151a24ee29ea1edf1c4bd8d8e06c7")
    version("11.00.00", sha256="d30ce727d0fbab07b49ab9a663b21b8f5057509121cfc139d84f3dde20e24718")
    version("10.30.00", sha256="38c5f5badb1a48e000f716f98830d6b4b5c6b32c0aee1470b9b84b6e50bdfc3f")
    version("10.26.00", sha256="f1d5adb4a1deea55c2343681190bb64b3d83188d4de62e96219dd9209f47300c")
    version("10.24.00", sha256="e1f3502a2a447207791cbfec6048ef82095c17c975132cb81b2e0dbfc2b25116")
    version("10.22.00", sha256="21b8a77a3d920536234de4b69a7c5ac6ce03e24fb857435912effe308fbf10db")
    version("10.20.07", sha256="ed8385113e6bd8c5a01f4a9e1fb0eb2737a76a3d8049864b0daeceb061d72e59") 
    version("10.16.00", sha256="b95ab4ceea7592dd318f19087cad3d0d997fd41fd05b18c6c3c07715ecd70db3")

    depends_on("cmake@3.20:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cetmodules", type="build")
    depends_on("nufinder", type="build")
    depends_on("larfinder", type="build")

    depends_on("canvas", type=("build", "link", "run"))
    depends_on("cetlib-except", type=("build", "link", "run"))
    depends_on("lardataobj", type=("build", "link", "run"))
    depends_on("nusimdata", type=("build", "link", "run"))
    depends_on("root", type=("build", "link", "run"))

    variant(
        "cxxstd",
        default="17",
        values=("14", "17", "20"),
        multi=False,
        description="Use the specified C++ standard when building.",
    )

    @cmake_preset
    def cmake_args(self):
        args = [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("CMAKE_MODULE_PATH", "%s/Modules;%s/Modules" %
                       (self.spec['nufinder'].prefix, self.spec['larfinder'].prefix)),
        ] 
        return args

    def url_for_version(self, version):
        return f"https://github.com/uboone/ubobj/archive/refs/tags/v{str(version).replace('.', '_')}.tar.gz"

    def setup_build_environment(self, env):
        print("Setting up ubobj build environment.", file=sys.stderr)
        prefix = Prefix(self.build_directory)
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(prefix, "lib"))
        env.set("UBOBJ_DIR", prefix)

    def setup_run_environment(self, env):
        print("Setting up ubobj run environment.", file=sys.stderr)

        env.prepend_path("CET_PLUGIN_PATH", os.path.join(self.prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(self.prefix, "lib"))
        env.set("UBOBJ_DIR", self.prefix)
