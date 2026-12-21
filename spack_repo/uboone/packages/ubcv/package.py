import sys, os
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *
from spack_repo.fnal_art.packages.fnal_github_package.package import *

class Ubcv(CMakePackage, FnalGithubPackage):
    """MicroBooNE computer vision reconstruction modules."""

    homepage = "https://github.com/uboone/ubcv"
    url = "https://github.com/uboone/ubcv/archive/refs/tags/v10_20_05.tar.gz"
    git = "https://github.com/uboone/ubcv.git"

    license("Apache-2.0")

    version("develop", branch="develop")
    version("11.02.01", sha256="c1386695586a3da132fd321701cdc5c0828a145abc37dcf3d955c80f5a392249")
    version("11.00.00", sha256="a1dc7a8743d2d4c06c512d030db4725f46629304f61ac7ed6422814e3af35515")
    version("10.32.00", sha256="ab8a8c6b3016fb909cd96433eff4959e725b7ffc80dc8c0ca4980f679d842ccb")
    version("10.27.00", sha256="dc99dc0a41ca699f02a1ec5da34d3da7b81c5b361a92409bc6a2209a6f2d8beb")
    version("10.26.00", sha256="37ebddfa2883713e4010379a1cdb9ac129517633b8dd024d09ef112363f71e89")
    version("10.24.00", sha256="a3ca6d406eef8feccd6a54cf765fb4d1d50be57f09d7a0442830a999a363be83")
    version("10.22.00", sha256="5ae470ae1ccfa148242773ca10ed86ffecd73c52327ff6aa3b7674ed98de2b1f")
    version("10.21.00", sha256="afb4768beda43b2a839cef7aaa81d2aafb5db847b6968d82552e3d46819c804e") 
    version("10.20.05", sha256="eed26a67ae6586f555d47ffad2710176c844c4532c1ef5af4ca4b98a2a3f2920")

    depends_on("cmake@3.20:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cetmodules", type="build")
    depends_on("nufinder", type="build")
    depends_on("larfinder", type="build")

    depends_on("larevt", type=("build", "link", "run"))
    depends_on("ubdl", type=("build", "link", "run"))
    depends_on("nusimdata", type=("build", "link", "run"))
    depends_on("ubevt", type=("build", "link", "run"))
    depends_on("ubreco", type=("build", "link", "run"))
    depends_on("ubsim", type=("build", "link", "run"))
    depends_on("torch-scatter", type=("build", "link", "run"))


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
        return f"https://github.com/uboone/ubcv/archive/refs/tags/v{str(version).replace('.', '_')}.tar.gz"

    def patch(self):
        filter_file('NO_CACHE', 'NO_CACHE NO_DEFAULT_PATH', 'Modules/Findlarcv.cmake')
        filter_file('NO_CACHE', 'NO_CACHE NO_DEFAULT_PATH', 'Modules/Findlarlite.cmake')
        filter_file('NO_CACHE', 'NO_CACHE NO_DEFAULT_PATH', 'Modules/Findublarcvapp.cmake')

    def setup_build_environment(self, env):
        print("Setting up ubcv build environment.", file=sys.stderr)
        prefix = Prefix(self.build_directory)
        env.prepend_path("FHICL_FILE_PATH", os.path.join(prefix, "job"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(prefix, "lib"))
        env.set("UBCV_DIR", prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")

    def setup_run_environment(self, env):
        print("Setting up ubcv run environment.", file=sys.stderr)

        env.prepend_path("FHICL_FILE_PATH", os.path.join(self.prefix, "job"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(self.prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(self.prefix, "lib"))
        env.set("UBCV_DIR", self.prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")
