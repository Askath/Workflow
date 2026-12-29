default:
    @just --list

setup target *extras:
    @python3 scripts/skills.py setup {{quote(target)}} {{quote(extras)}}

install-skills target *extras:
    @python3 scripts/skills.py install {{quote(target)}} {{quote(extras)}}

update-skills target *extras:
    @python3 scripts/skills.py update {{quote(target)}} {{quote(extras)}}

doctor target *extras:
    @python3 scripts/skills.py doctor {{quote(target)}} {{quote(extras)}}

test:
    @sh scripts/test.sh
