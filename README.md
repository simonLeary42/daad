# [daad](): [D]()iscord [A]()NSI [ad]()apter

Converts ANSI color escape sequences from stdin into the limited 4-bit sequences supported by discord.
Selects the Discord color with the lowest Euclidian distance to the target color.

## Demo

```sh
git diff --color=always
```

![image](https://github.com/user-attachments/assets/6be07cee-fc2a-4437-a623-23adc6dc2f01)

```sh
git diff --color=always | discord-ansi-adapter | discord-message
```

![image](https://github.com/user-attachments/assets/941d3594-b8a0-4f0f-9944-02e70b4b209c)

## Usage

To adapt the ANSI escape sequences:

```sh
some command here | discord-ansi-adapter
```

To break up stanard input into messages that are <2000 characters long and HTTP POST to a Discord webhook URL:

```sh
# setup a discord webhook
export DISCORD_WEBHOOK_URL='...'
some command here | discord-message
```

</details>

## Installation

```shell
uv tool install 'git+https://github.com/simonLeary42/daad'
# or...
pip install 'git+https://github.com/simonLeary42/daad'
```

`daad` has zero dependencies.
