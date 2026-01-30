python3 -m venv .venv
source .venv/bin/activate

pip3 install aqtinstall

aqt install-qt mac desktop 6.10.1 --modules all -O deps/Qt6

deactivate
