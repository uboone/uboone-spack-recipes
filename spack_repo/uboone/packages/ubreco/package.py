import sys, os
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *
from spack_repo.fnal_art.packages.fnal_github_package.package import *

class Ubreco(CMakePackage, FnalGithubPackage):
    """MicroBooNE reconstruction modules."""

    homepage = "https://github.com/uboone/ubreco"
    url = "https://github.com/uboone/ubreco/archive/refs/tags/v10_20_05.tar.gz"
    git = "https://github.com/uboone/ubreco.git"

    license("Apache-2.0")

    version("develop", branch="develop")
    version("11.02.01", sha256="f27abdbfed1c370566d53b782b2e8fda8b299a0f17b3f18600e4defc8f11bc5d")
    version("11.00.00", sha256="3a08ae12378cdedc4ce6b57cc2aec4cd423afccf638ae2a13a44be9ef7a9435f")
    version("10.32.00", sha256="d985565d2ebc3a4729570091bd7ef7b28b2f8fa9518c20d340d9110ac87b1ae0")
    version("10.27.00", sha256="274529d3f803eaf0cad1531efd047be3f867e096868a249d036721fca660aadd")
    version("10.26.00", sha256="f0e3b89c27edb19881bbc50f7636680e73ede44be3453c72014a148257b27f19")
    version("10.24.00", sha256="5f5c0d0a043801987052b00b82b30c5c566ec44182f1799f9494a3f88cf42dc5")
    version("10.22.00", sha256="7b25037fa94fe2dc99cdc88bdedbee1839c581927a20bcde102902102754ce49")
    version("10.21.00", sha256="eb95a6c11158a3db22195fd4cc343f59e25f767e775125129fef811616afbb2a") 
    version("10.20.05", sha256="b27408373a425582cae082ab43a1a66e343a8dc95ef188689935c002581e6366")

    depends_on("cmake@3.20:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cetmodules", type="build")
    depends_on("nufinder", type="build")
    depends_on("larfinder", type="build")

    depends_on("torch-scatter", type=("build", "link", "run"))
    depends_on("eigen", type=("build", "link", "run"))
    depends_on("larreco", type=("build", "link", "run"))
    depends_on("larpandora", type=("build", "link", "run"))
    depends_on("nugen", type=("build", "link", "run"))
    depends_on("nutools", type=("build", "link", "run"))
    depends_on("ubsim", type=("build", "link", "run"))
    depends_on("llvm", type=("build", "link", "run"))

    variant(
        "cxxstd",
        default="17",
        values=("14", "17", "20"),
        multi=False,
        description="Use the specified C++ standard when building.",
    )

    def patch(self):
        filter_file("cet_cmake_env\(\)",
                'cet_cmake_env()\nset(ubreco_FW_DIR, "scripts")',
                "CMakeLists.txt")
        cmakefiles = [ "ubreco/BlipReco/CMakeLists.txt",
                "ubreco/MicroBooNEPandora/scripts/CMakeLists.txt"]
        filter_file("install_fw\(LIST ${txt_file}\)",
                "install(FILES ${txt_file} DESTINATION ${ubreco_FW_DIR})",
                *cmakefiles)

    @cmake_preset
    def cmake_args(self):
        args = [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("CMAKE_MODULE_PATH", "%s/Modules;%s/Modules" %
                       (self.spec['nufinder'].prefix, self.spec['larfinder'].prefix)),
        ] 
        return args

    def url_for_version(self, version):
        return f"https://github.com/uboone/ubreco/archive/refs/tags/v{str(version).replace('.', '_')}.tar.gz"

    def setup_build_environment(self, env):
        print("Setting up ubreco build environment.", file=sys.stderr)
        prefix = Prefix(self.build_directory)
        env.prepend_path("FHICL_FILE_PATH", os.path.join(prefix, "job"))
        env.prepend_path("FW_SEARCH_PATH", os.path.join(prefix, "scripts"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(self.spec['llvm'].prefix, "lib"))
        env.set("UBRECO_DIR", prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")
        env.prune_duplicate_paths("FW_SEARCH_PATH")

    def setup_run_environment(self, env):
        print("Setting up ubreco run environment.", file=sys.stderr)

        env.prepend_path("FHICL_FILE_PATH", os.path.join(self.prefix, "job"))
        env.prepend_path("FW_SEARCH_PATH", os.path.join(self.prefix, "scripts"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(self.prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(self.prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(self.spec['llvm'].prefix, "lib"))
        env.set("UBRECO_DIR", self.prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")
        env.prune_duplicate_paths("FW_SEARCH_PATH")
