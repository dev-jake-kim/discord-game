# discord-game

[한국어](#한국어) | [English](#english)

## 한국어

디스코드의 "OOO 플레이 중"에 원하는 게임 이름을 띄우는 Windows용 프로그램입니다.
설정 파일만 고치면 이름, 문구, 이미지, 버튼을 바꿀 수 있습니다.

![디스코드 프로필에 '내 맘대로 게임'이 플레이 중으로 표시된 화면](images/preview.png)

- 디스코드 앱의 공식 Rich Presence 기능을 사용합니다. 계정 토큰이나 비밀번호가 필요 없습니다.
- 켜 둔 채로 설정 파일을 저장하면 몇 초 안에 반영됩니다.
- 디스코드를 껐다 켜면 자동으로 다시 연결합니다.

### 준비물

- Windows
- [Python](https://www.python.org/downloads/) 3.11 이상 (설치할 때 **Add python.exe to PATH** 체크, 추가 라이브러리 필요 없음)
- 로그인된 디스코드 데스크톱 앱 (웹 버전은 지원하지 않습니다)

### 사용법

1. **Code → Download ZIP**으로 저장소를 받아 압축을 풉니다.
2. `start.bat`을 더블클릭합니다. 처음 실행하면 같은 폴더에 `config.toml`이 생깁니다.
3. `config.toml`을 메모장으로 열어 원하는 대로 고치고 저장합니다.

창이 열려 있는 동안만 표시됩니다. 끄려면 창을 닫으세요.

### 설정 (`config.toml`)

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

### 표시되지 않을 때

- 디스코드 설정의 활동 개인정보에서 활동 상태 공유가 켜져 있는지 확인하세요.
- 내 상태가 "오프라인 표시"이면 활동도 보이지 않습니다.
- 버튼은 내 화면에서 안 보이거나 눌리지 않을 수 있습니다. 다른 계정으로 확인하세요.

## English

A small Windows program that shows any game name you like in your Discord "Playing ..." status.
Edit one config file to change the name, text, images and buttons.

![Discord profile showing a custom game name as the current activity](images/preview.png)

- Uses the Discord app's official Rich Presence feature. No account token or password needed.
- Changes to the config file are applied within seconds, without a restart.
- Reconnects automatically when Discord is restarted.

### Requirements

- Windows
- [Python](https://www.python.org/downloads/) 3.11 or later (check **Add python.exe to PATH** during setup; no extra libraries needed)
- The Discord desktop app, logged in (the web version is not supported)

### Usage

1. Download the repository with **Code → Download ZIP** and extract it.
2. Double-click `start.bat`. The first run creates `config.toml` in the same folder.
3. Open `config.toml` in a text editor, change what you like, and save.

The status is shown only while the window is open. Close the window to stop.

The program's messages and the comments in `config.toml` are in Korean; see the table below for each setting.

### Settings (`config.toml`)

| Key | Description |
| --- | --- |
| `client_id` | Discord application ID (required) |
| `name` | Game name to show (required) |
| `details`, `state` | Lines of text shown under the game name |
| `show_elapsed` | Show elapsed time (`true` / `false`) |
| `large_image`, `small_image` | Image URL (`https://...`) or the name of an image uploaded to the portal |
| `large_text`, `small_text` | Text shown when hovering over the image |
| `[[buttons]]` | Buttons (up to 2, each with `label` and `url`) |

The name and text values must be 2 to 128 characters long. Set unused text and image values to `""`.

You can keep the default `client_id`. To use your own application, create one in the
[Discord Developer Portal](https://discord.com/developers/applications) and enter its Application ID.

### Status not showing?

- Check that activity sharing is turned on in Discord's activity privacy settings.
- Your activity is hidden while your status is set to Invisible.
- Buttons may be missing or unclickable on your own screen. Check from another account.
