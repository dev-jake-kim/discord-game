# discord-game

디스코드의 "OOO 플레이 중"에 원하는 게임 이름을 띄우는 Windows용 프로그램입니다.
설정 파일만 고치면 이름, 문구, 이미지, 버튼을 바꿀 수 있습니다.

- 디스코드 앱의 공식 Rich Presence 기능을 사용합니다. 계정 토큰이나 비밀번호가 필요 없습니다.
- 켜 둔 채로 설정 파일을 저장하면 몇 초 안에 반영됩니다.
- 디스코드를 껐다 켜면 자동으로 다시 연결합니다.

## 사용법

### exe로 실행 (Python 필요 없음)

1. `discord-game.exe`를 새 폴더에 넣습니다. ([만드는 방법](#exe-직접-만들기))
2. 디스코드 데스크톱 앱을 켜고 로그인합니다. (웹 버전은 지원하지 않습니다.)
3. `discord-game.exe`를 실행합니다. 처음 실행하면 같은 폴더에 `config.toml`이 생깁니다.
4. `config.toml`을 메모장으로 열어 원하는 대로 고치고 저장합니다.

창이 열려 있는 동안만 표시됩니다. 끄려면 창을 닫으세요.

> 서명하지 않은 프로그램이라 Windows 보안 경고가 뜨거나 백신이 오탐할 수 있습니다.
> Windows 11의 **스마트 앱 컨트롤**이 켜진 컴퓨터에서는 아예 실행되지 않습니다.
> 이럴 때는 보안 기능을 끄지 말고 아래 방법으로 Python에서 실행하세요.

### Python으로 실행

Python 3.11 이상이 필요합니다. 추가 라이브러리는 필요 없습니다.
저장소를 내려받아 `start.bat`을 더블클릭하거나 다음을 실행합니다.

```
python presence.py
```

## 설정 (`config.toml`)

| 항목 | 설명 |
| --- | --- |
| `client_id` | Discord 애플리케이션 ID (필수) |
| `name` | 표시할 게임 이름 (필수) |
| `details`, `state` | 게임 이름 아래에 나오는 문구 |
| `show_elapsed` | 경과 시간 표시 여부 (`true` / `false`) |
| `large_image`, `small_image` | 이미지 주소(`https://...`) 또는 포털에 올린 이미지 이름 |
| `large_text`, `small_text` | 이미지에 마우스를 올리면 나오는 문구 |
| `[[buttons]]` | 버튼 (최대 2개, `label`과 `url`) |

이름과 문구는 2~128자여야 하고, 쓰지 않는 항목은 `""`로 비워 두면 됩니다.

기본 `client_id`를 그대로 써도 됩니다. 자신의 애플리케이션을 쓰려면
[Discord Developer Portal](https://discord.com/developers/applications)에서 만든 뒤
Application ID를 넣으세요.

## 표시되지 않을 때

- 디스코드 설정의 활동 개인정보에서 활동 상태 공유가 켜져 있는지 확인하세요.
- 내 상태가 "오프라인 표시"이면 활동도 보이지 않습니다.
- 버튼은 내 화면에서 안 보이거나 눌리지 않을 수 있습니다. 다른 계정으로 확인하세요.

## exe 직접 만들기

```
pip install pyinstaller
pyinstaller --onefile --name discord-game --add-data "config.example.toml;." presence.py
```

`dist\discord-game.exe`가 만들어집니다.
