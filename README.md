# Intelligence Diversity Lab

호석님의 CAL-IDL 연구 축을 장기적으로 축적하기 위한 저장소.

이 저장소는 승인된 CAL-IDL 결과물을 누적하고, 독립적인 정적 HTML 아카이브를 유지한다.

## 목적
- 인간과 다양한 형태의 지능이 함께 존재하는 미래에 대한 연구를 축적한다.
- 승인된 리서치 노트를 일관된 구조로 남긴다.
- 나중에 hohocoach.xyz의 IDL entry와 연결하기 쉽게 만든다.

## 기본 구조
```text
IntellegenceDiversityLab/
  research/
    YYYY/
      YYYY-MM-DD-[slug].md
  core/
  views/
  scripts/
  data/
  site/
  .github/workflows/
```

## 운영 원칙
- 승인된 결과물만 공개용 archive에 포함한다.
- 초안 생성과 승인 이후 반영은 구분한다.
- 가능하면 한글/영문 병기 구조를 유지한다.
- 정적 HTML은 `scripts/build-site.py`가 생성한 `site/` 산출물만 배포 대상으로 사용한다.
- 유지보수를 위해 `core/`, `views/`, `scripts/` 책임 분리를 유지한다.
