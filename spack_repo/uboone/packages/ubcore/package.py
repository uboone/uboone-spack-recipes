import sys, os
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *
from spack_repo.fnal_art.packages.fnal_github_package.package import *

class Ubcore(CMakePackage, FnalGithubPackage):
    """MicroBooNE framework plugins and core reconstruction utilities."""

    homepage = "https://github.com/uboone/ubcore"
    url = "https://github.com/uboone/ubcore/archive/refs/tags/v10_20_02.tar.gz"
    git = "https://github.com/uboone/ubcore.git"

    license("Apache-2.0")

    version("develop", branch="develop")
    version("11.01.00", sha256="f09bfc5b8cb45b0a84f2535b787d869ac23a06cf3ab57a89abd9a3afdfa4f198")
    version("11.00.00", sha256="0eb0d7371c577ac6121d74abe286cea2f1d79a8194265a556fdb3933b6daa685")
    version("10.30.00", sha256="3695d6921ddcaf965e5a451bba339a5adde81d6f1eff15518c8351d6f40391ad")
    version("10.27.00", sha256="0248140eb4dc9da5653da84eb4a52365e98d0842fa50380a43c47b6d2ab28111")
    version("10.26.00", sha256="53603a51d10d6909c71cd979738f34324d008a24aa986d1894cbdcf8ea046acd")
    version("10.24.00", sha256="df3393d7b51b92d6462d4a2caa7a340dd6ce6dcc59c13c2f6bdd779892f4d9e0")
    version("10.22.00", sha256="69e2021ddb849a88f58b3b0d5031015885bfcb9a910a8418088d1af907cb4d95")
    version("10.20.07", sha256="5a51fd78526a46998f56e29e315e8a5a927f7fdfab83300ed2dd539087fe7adb") 
    version("10.20.02", sha256="9350fcf4ee886d4c5f241ef0daa79689bc8188a1d13fd77283e6c6965c5f1fd1")

    depends_on("cmake@3.20:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cetmodules", type="build")
    depends_on("nufinder", type="build")
    depends_on("larfinder", type="build")

    depends_on("art", type=("build", "link", "run"))
    depends_on("art-root-io", type=("build", "link", "run"))
    depends_on("canvas", type=("build", "link", "run"))
    depends_on("cetlib", type=("build", "link", "run"))
    depends_on("cetlib-except", type=("build", "link", "run"))
    depends_on("fhicl-cpp", type=("build", "link", "run"))
    depends_on("larcore", type=("build", "link", "run"))
    depends_on("lardata", type=("build", "link", "run"))
    depends_on("lardataobj", type=("build", "link", "run"))
    depends_on("nusimdata", type=("build", "link", "run"))
    depends_on("root", type=("build", "link", "run"))
    depends_on("ubobj", type=("build", "link", "run"))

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
        return f"https://github.com/uboone/ubcore/archive/refs/tags/v{str(version).replace('.', '_')}.tar.gz"

    def setup_build_environment(self, env):
        print("Setting up ubcore build environment.", file=sys.stderr)
        prefix = Prefix(self.build_directory)
        env.prepend_path("FHICL_FILE_PATH", os.path.join(prefix, "job"))
        env.prepend_path("FW_SEARCH_PATH", os.path.join(prefix, "gdml"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(prefix, "lib"))
        env.set("UBCORE_DIR", prefix)

    def setup_run_environment(self, env):
        print("Setting up ubcore run environment.", file=sys.stderr)

        env.prepend_path("FHICL_FILE_PATH", os.path.join(self.prefix, "job"))
        env.prepend_path("FW_SEARCH_PATH", os.path.join(self.prefix, "gdml"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(self.prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(self.prefix, "lib"))
        env.set("UBCORE_DIR", self.prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")
        env.prune_duplicate_paths("FW_SEARCH_PATH")
