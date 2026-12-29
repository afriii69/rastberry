
#!/bin/bash

set -Eeuo pipefail

if [ "$EUID" -ne 0 ]; then
    exec sudo -E bash "$0" "$@"
fi

p_dir="$(cd "$(dirname "$0")" && pwd)"
cd "$p_dir"

packages=(
    python3
    python3-pip
    python3-serial
    git
    curl
    unzip
    gcc-avr
    avr-libc
    avrdude
)

if ! apt-get check; then
    apt-get update
    apt-get --fix-broken install -y
    dpkg --configure -a
    apt-get check
fi

if ! apt-get install -y "${packages[@]}"; then
    apt-get update
    apt-get --fix-broken install -y
    dpkg --configure -a
    apt-get install -y "${packages[@]}"
fi

if ! python3 -m pip show virtualenv >/dev/null 2>&1; then
    python3 -m pip install --user --upgrade virtualenv
fi

if [ ! -x "$p_dir/vrastberry/bin/python" ]; then
    python3 -m virtualenv \
        --system-site-packages \
        "$p_dir/vrastberry"
fi

py="$p_dir/vrastberry/bin/python"
pip="$p_dir/vrastberry/bin/pip"

"$py" -m pip install --upgrade pip
"$pip" install -r "$p_dir/requirements.txt"

if ! command -v arduino-cli >/dev/null 2>&1; then
    tmp_dir="$(mktemp -d)"
    trap 'rm -rf "$tmp_dir"' EXIT

    curl -fsSL \
        https://raw.githubusercontent.com/arduino/arduino-cli/master/install.sh \
        | BINDIR="$tmp_dir" sh

    install "$tmp_dir/arduino-cli" /usr/local/bin/arduino-cli

    rm -rf "$tmp_dir"
    trap - EXIT
fi

arduino-cli config init
arduino-cli core update-index
arduino-cli core install arduino:avr
arduino-cli lib install Servo

if [ ! -f "$p_dir/rastberry-cli" ]; then
    printf 'Error: rastberry-cli not found.\n' >&2
    exit 1
fi

if [ ! -f "$p_dir/project/main.py" ]; then
    printf 'Error: project/main.py not found.\n' >&2
    exit 1
fi

chmod +x "$p_dir/rastberry-cli"

cat > /usr/local/bin/rastberry <<EOF
#!/bin/bash
exec "$p_dir/rastberry-cli" "\$@"
EOF

chmod +x /usr/local/bin/rastberry

printf '\nInstallation completed.\n'
printf '\nCommands:\n'
printf '  rastberry help\n'
printf '  rastberry version\n'
printf '  rastberry compile --board uno\n'
printf '  rastberry compile --board nano\n'
printf '  rastberry compile --board nano-old\n'
printf '  rastberry run\n'
