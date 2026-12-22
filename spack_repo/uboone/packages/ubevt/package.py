import sys, os
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *
from spack_repo.fnal_art.packages.fnal_github_package.package import *

class Ubevt(CMakePackage, FnalGithubPackage):
    """MicroBooNE event-level reconstruction and utility plugins."""

    homepage = "https://github.com/uboone/ubevt"
    url = "https://github.com/uboone/ubevt/archive/refs/tags/v10_20_02.tar.gz"
    git = "https://github.com/uboone/ubevt.git"

    license("Apache-2.0")

    version("develop", branch="develop")
    version("11.02.01", sha256="a8a8a48b2582ca68ebb8b39322bf0a898ec10c7e42545f00da6c5cf1e22dbc8d")
    version("11.00.00", sha256="8b7b0627b3611bbe64a5c871b724fbbb342d004b8dfd93652ff91d072c018b61")
    version("10.30.00", sha256="76a93ee208795d1cfb859419e8a92c3d092badb7a2168383236ee3c697ea1e50")
    version("10.27.00", sha256="d7f0ed4a0d6a68f6ecd51f1cba1cad23bc7f9c5e8f1bf1ef55a67c95c1975293")
    version("10.26.00", sha256="c9141017b239ba8bc23fbccbf1517acb48b1288999e5d3fd71b8b3db874e4c05")
    version("10.24.00", sha256="6f1d07c2e3a524a28e02cdc732995a0535d4089f72621c64a0f19fceede1bce7")
    version("10.22.00", sha256="c787bec009c41d1d062cdc94111493fad572580dbf6fc539fd1b7500228224c1")
    version("10.20.07", sha256="eb991f8b460f16f52262b04e441db8be0820f66b22be20b382158fe97a96944d") 
    version("10.20.02", sha256="64b19bd32a34a0fd81ac0f62cd679333cd261d239a810f9d9ff59731c2c748fc")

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
    depends_on("gallery", type=("build", "link", "run"))
    depends_on("gsl", type=("build", "link", "run"))
    depends_on("ifdh-art", type=("build", "link", "run"))
    depends_on("larcore", type=("build", "link", "run"))
    depends_on("larcorealg", type=("build", "link", "run"))
    depends_on("larcoreobj", type=("build", "link", "run"))
    depends_on("lardata", type=("build", "link", "run"))
    depends_on("lardataalg", type=("build", "link", "run"))
    depends_on("lardataobj", type=("build", "link", "run"))
    depends_on("larevt", type=("build", "link", "run"))
    depends_on("lareventdisplay", type=("build", "link", "run"))
    depends_on("messagefacility", type=("build", "link", "run"))
    depends_on("nurandom", type=("build", "link", "run"))
    depends_on("root", type=("build", "link", "run"))
    depends_on("ubcore", type=("build", "link", "run"))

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
        return f"https://github.com/uboone/ubevt/archive/refs/tags/v{str(version).replace('.', '_')}.tar.gz"

    def setup_build_environment(self, env):
        print("Setting up ubevt build environment.", file=sys.stderr)
        prefix = Prefix(self.build_directory)
        env.prepend_path("FHICL_FILE_PATH", os.path.join(prefix, "job"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(prefix, "lib"))
        env.set("UBEVT_DIR", prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")

    def setup_run_environment(self, env):
        print("Setting up ubevt run environment.", file=sys.stderr)

        env.prepend_path("FHICL_FILE_PATH", os.path.join(self.prefix, "job"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(self.prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(self.prefix, "lib"))
        env.set("UBEVT_DIR", self.prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")
