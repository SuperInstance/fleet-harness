"""Manifest of all fleet repos with build/test commands."""

FLEET_REPOS = {
    # Rust crates
    'fleet-proto-rs': {
        'lang': 'rust',
        'build': 'cargo build',
        'test': 'cargo test',
        'url': 'https://github.com/SuperInstance/fleet-proto-rs',
    },
    'fleet-topology-rs': {
        'lang': 'rust',
        'build': 'cargo build',
        'test': 'cargo test',
        'url': 'https://github.com/SuperInstance/fleet-topology-rs',
    },
    # Python packages
    'physics-clock': {
        'lang': 'python',
        'build': 'pip install -e .',
        'test': 'pytest tests/',
        'url': 'https://github.com/SuperInstance/physics-clock',
    },
    'fold-compression': {
        'lang': 'python',
        'build': 'pip install -e .',
        'test': 'pytest tests/',
        'url': 'https://github.com/SuperInstance/fold-compression',
    },
    'temporal-flux': {
        'lang': 'python',
        'build': 'pip install -e .',
        'test': 'pytest tests/',
        'url': 'https://github.com/SuperInstance/temporal-flux',
    },
    'fleet-raid5': {
        'lang': 'python',
        'build': 'pip install -e .',
        'test': 'pytest tests/',
        'url': 'https://github.com/SuperInstance/fleet-raid5',
    },
    'insight-cfp-bridge': {
        'lang': 'python',
        'build': 'pip install -e .',
        'test': 'pytest tests/',
        'url': 'https://github.com/SuperInstance/insight-cfp-bridge',
    },
    'fleet-integration': {
        'lang': 'python',
        'build': 'pip install -e .',
        'test': 'pytest tests/',
        'url': 'https://github.com/SuperInstance/fleet-integration',
    },
    # CUDA/C
    'eisenstein-cuda': {
        'lang': 'cuda',
        'build': 'nvcc -O3 -arch=sm_86 -I include test_eisenstein.cu -o test_eisenstein',
        'test': './test_eisenstein',
        'url': 'https://github.com/SuperInstance/eisenstein-cuda',
    },
    'fleet-constraint-kernel': {
        'lang': 'cuda',
        'build': 'nvcc -O3 -arch=sm_86 test_fleet_constraint.cu -o test_fleet',
        'test': './test_fleet',
        'url': 'https://github.com/SuperInstance/fleet-constraint-kernel',
    },
    # FPGA/Verilog
    'snap-lut': {
        'lang': 'verilog',
        'build': 'yosys synth_snap.ys',
        'test': 'python3 generate_snap_table.py --verify',
        'url': 'https://github.com/SuperInstance/snap-lut',
    },
    'snap-lut-eisenstein': {
        'lang': 'verilog',
        'build': 'yosys synth_eisenstein_snap.ys',
        'test': 'python3 generate_eisenstein_snap_table.py --verify',
        'url': 'https://github.com/SuperInstance/snap-lut-eisenstein',
    },
    # Browser demos
    'constraint-demo': {
        'lang': 'html',
        'build': 'echo "No build needed"',
        'test': 'echo "Open index.html in browser"',
        'url': 'https://github.com/SuperInstance/constraint-demo',
    },
    # Documentation
    'fleet-ecosystem': {
        'lang': 'docs',
        'build': 'echo "No build needed"',
        'test': 'echo "README only"',
        'url': 'https://github.com/SuperInstance/fleet-ecosystem',
    },
    'fleet-formal-proofs': {
        'lang': 'docs',
        'build': 'echo "No build needed"',
        'test': 'echo "Proofs are markdown"',
        'url': 'https://github.com/SuperInstance/fleet-formal-proofs',
    },
    'paper-zero-crypto': {
        'lang': 'docs',
        'build': 'echo "No build needed"',
        'test': 'echo "Paper is markdown"',
        'url': 'https://github.com/SuperInstance/paper-zero-crypto-fleet-security',
    },
}
