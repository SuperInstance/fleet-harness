# fleet-harness — CI Backbone for the Fleet

Clone. Build. Test. Report. One command for the entire fleet.

## Quick Start
```bash
pip install fleet-harness
fleet-harness clone   # clone all repos
fleet-harness build   # build everything
fleet-harness test    # run all tests
fleet-harness report  # summary
```

Or run all steps at once:
```bash
fleet-harness clone build test report
```

## What It Does
- Maintains manifest of all fleet repos with build/test commands
- Clones all repos to a workspace (`/tmp/fleet-ci` by default)
- Builds each repo with its native toolchain
- Runs each repo's test suite
- Generates a summary report with ✅/❌ status

## Repo Coverage
- **Rust:** fleet-proto-rs, fleet-topology-rs
- **Python:** physics-clock, fold-compression, temporal-flux, fleet-raid5, insight-cfp-bridge, fleet-integration
- **CUDA:** eisenstein-cuda, fleet-constraint-kernel
- **Verilog:** snap-lut, snap-lut-eisenstein
- **HTML:** constraint-demo
- **Docs:** fleet-ecosystem, fleet-formal-proofs, paper-zero-crypto

## GitHub Actions
Generate a CI workflow:
```python
from fleet_harness.ci import write_workflow
write_workflow()  # writes .github/workflows/fleet-ci.yml
```

## License
Apache 2.0
