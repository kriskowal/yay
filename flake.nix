{
  description = "YAY: more than JSON, less than YAML";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs =
    { self, nixpkgs }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "x86_64-darwin"
        "aarch64-darwin"
      ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in
    {
      packages = forAllSystems (
        pkgs:
        let
          # The whole repository, named so sourceRoot can pick a subdirectory.
          repo = pkgs.lib.cleanSourceWith {
            src = ./.;
            name = "source";
          };
        in
        rec {
          binyay = pkgs.rustPlatform.buildRustPackage {
            pname = "binyay";
            version = (builtins.fromTOML (builtins.readFile ./rust/binyay/Cargo.toml)).package.version;
            src = ./rust;
            cargoLock.lockFile = ./rust/Cargo.lock;
            cargoBuildFlags = [
              "-p"
              "binyay"
            ];
            cargoTestFlags = [
              "-p"
              "binyay"
            ];
            meta = {
              description = "YAY command-line tool for parsing, formatting, and transcoding YAY documents";
              homepage = "https://yay.kriskowal.com/";
              license = pkgs.lib.licenses.asl20;
              mainProgram = "yay";
            };
          };
          # The Python library, for python3.withPackages (ps: [ libyay-python ]).
          libyay-python = pkgs.python3Packages.buildPythonPackage {
            pname = "libyay";
            version = (builtins.fromTOML (builtins.readFile ./python/pyproject.toml)).project.version;
            pyproject = true;
            src = repo;
            sourceRoot = "source/python";
            build-system = [ pkgs.python3Packages.setuptools ];
            nativeCheckInputs = [ pkgs.python3Packages.pytestCheckHook ];
            pythonImportsCheck = [ "libyay" ];
            meta = {
              description = "A parser and serializer for the YAY data format";
              homepage = "https://yay.kriskowal.com/";
              license = pkgs.lib.licenses.asl20;
            };
          };

          # The C library: lib/libyay.a, include/yay.h, and a pkg-config file.
          libyay-c = pkgs.stdenv.mkDerivation {
            pname = "libyay-c";
            version = "unstable-${self.shortRev or "dirty"}";
            src = repo;
            sourceRoot = "source/c";
            doCheck = true;
            checkTarget = "test";
            installPhase = ''
              runHook preInstall
              install -Dm644 libyay.a $out/lib/libyay.a
              install -Dm644 yay.h $out/include/yay.h
              mkdir -p $out/lib/pkgconfig
              cat > $out/lib/pkgconfig/libyay.pc <<EOF
              prefix=$out
              Name: libyay
              Description: A parser for the YAY data format
              Version: unstable-${self.shortRev or "dirty"}
              Libs: -L$out/lib -lyay -lm
              Cflags: -I$out/include
              EOF
              runHook postInstall
            '';
            meta = {
              description = "A parser for the YAY data format, in C";
              homepage = "https://yay.kriskowal.com/";
              license = pkgs.lib.licenses.asl20;
            };
          };

          # The JavaScript library, at lib/node_modules/libyay (NODE_PATH-ready).
          libyay-js = (pkgs.buildNpmPackage.override { nodejs = pkgs.nodejs_22; }) {
            pname = "libyay";
            version = (builtins.fromJSON (builtins.readFile ./js/libyay/package.json)).version;
            src = repo;
            sourceRoot = "source/js/libyay";
            npmDepsHash = "sha256-FDf2evyjdRNadzJkkZYjOXiTvsJDkXzQjhCR7HKC0S4=";
            dontNpmBuild = true;
            doCheck = true;
            checkPhase = ''
              runHook preCheck
              npm test
              runHook postCheck
            '';
            meta = {
              description = "A parser and serializer for the YAY data format, in JavaScript";
              homepage = "https://yay.kriskowal.com/";
              license = pkgs.lib.licenses.asl20;
            };
          };

          default = binyay;
        }
      );
    };
}
