set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" &>/dev/null && pwd)"

cd "$SCRIPT_DIR"

if [ -e "./runtime/bin/python3" ]; then
    :
else
    CommandlineToolPath=$(xcode-select -p)
    PYTHON1="${CommandlineToolPath}/Library/Frameworks/Python3.framework/Versions/3.9/Python3"
    PYTHON2="${CommandlineToolPath}/Library/Frameworks/Python3.framework/Versions/3.9/Resources/Python.app/Contents/MacOS/Python"

    ln -sfn $PYTHON1 ./runtime/.Python
    ln -sfn $PYTHON2 ./runtime/bin/python
    ln -sfn $PYTHON2 ./runtime/bin/python3
    ln -sfn $PYTHON2 ./runtime/bin/python3.9
fi

if [ -e "./runtime/bin/python3" ]; then
    :
else
    echo "No Such File: $PYTHON2"
    echo "CommandlineToolPath Error"
    exit 1
fi


source "./runtime/bin/activate"
"./runtime/bin/python3" GPT_SoVITS/inference_webui_with_deepseek.py zh_CN