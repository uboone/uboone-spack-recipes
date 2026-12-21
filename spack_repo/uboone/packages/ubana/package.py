import sys, os
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *
from spack_repo.fnal_art.packages.fnal_github_package.package import *

class Ubana(CMakePackage, FnalGithubPackage):
    """MicroBooNE analysis modules."""

    homepage = "https://github.com/uboone/ubana"
    url = "https://github.com/uboone/ubana/archive/refs/tags/v10_20_05.tar.gz"
    git = "https://github.com/uboone/ubana.git"

    license("Apache-2.0")

    version("develop", branch="develop")
    version("11.02.01", sha256="e1c649a64121d754b06329d36a47db82e7a944becc65987fbc6392696a66a06a")
    version("11.00.00", sha256="b854599733cbc07cb07e43181fc3ddce6091135b005d915f17c597472ea30207")
    version("10.32.00", sha256="0ee8cfbd1a36f8710cd05ed87a529fc2ad26cf23c4f3233446d606fe2053474c")
    version("10.27.00", sha256="5718dee18d64f8f942415311cf0220b58dfba07e8632728373ab43d43a8fd05a")
    version("10.26.00", sha256="1d9ea3c191eb9c3511ecf1306a6fcdcabb588033ff81cb735a7df2ccdf652ce6")
    version("10.24.00", sha256="f0c82c09f720f05db6856c94ac1e211b7e4401a86910b3fac027b4c0d004829a")
    version("10.22.00", sha256="3c8b9ddc75a33cb2d9f4fdf103a296c41eae6016c1bd0d5add133dc4cfd61eaf")
    version("10.21.00", sha256="a3057c526794f6e2c691fcb663b2ba3f37dd99e4c8730a622a89e13d9d70588b") 
    version("10.20.05", sha256="019e329075b3c8d5616cf3ce1d84ff663a4441ed42240066459612c2dd655e6e")

    depends_on("cmake@3.20:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cetmodules", type="build")
    depends_on("nufinder", type="build")
    depends_on("larfinder", type="build")

    depends_on("eigen", type=("build", "link", "run"))
    depends_on("larana", type=("build", "link", "run"))
    depends_on("larpandora", type=("build", "link", "run"))
    depends_on("ubcv", type=("build", "link", "run"))
    depends_on("ubraw", type=("build", "link", "run"))
    depends_on("swtrigger", type=("build", "link", "run"))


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
                       (self.spec['nufinder'].prefix, self.spec['larfinder'].prefix))
        ] 
        return args


    def url_for_version(self, version):
        return f"https://github.com/uboone/ubana/archive/refs/tags/v{str(version).replace('.', '_')}.tar.gz"

    def setup_build_environment(self, env):
        print("Setting up ubana build environment.", file=sys.stderr)
        prefix = Prefix(self.build_directory)
        env.prepend_path("FHICL_FILE_PATH", os.path.join(prefix, "job"))
        env.prepend_path("FW_SEARCH_PATH", os.path.join(prefix, "scripts"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(prefix, "lib"))
        env.set("UBANA_DIR", prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")
        env.prune_duplicate_paths("FW_SEARCH_PATH")

    def setup_run_environment(self, env):
        print("Setting up ubana run environment.", file=sys.stderr)

        env.prepend_path("FHICL_FILE_PATH", os.path.join(self.prefix, "job"))
        env.prepend_path("FW_SEARCH_PATH", os.path.join(self.prefix, "scripts"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(self.prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(self.prefix, "lib"))
        env.set("UBANA_DIR", self.prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")
        env.prune_duplicate_paths("FW_SEARCH_PATH")
