{
  description = "Python learning environment (DevOps and file management track)";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" "x86_64-darwin" "aarch64-darwin" ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in
    {
      devShells = forAllSystems (pkgs: {
        default = pkgs.mkShell {
          packages = [
            (pkgs.python3.withPackages (ps: [ ps.pytest ]))
            pkgs.pyright # language server for Neovim (LSP)
            pkgs.ruff # linter and formatter
          ];
          shellHook = ''
            echo "Python learning shell: $(python --version)"
            echo "Run lesson tests with: pytest"
          '';
        };
      });
    };
}
