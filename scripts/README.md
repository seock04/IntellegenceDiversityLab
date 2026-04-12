# Build Scripts

- `build-site.py`: build orchestration entrypoint. 승인된 markdown 문서를 읽고, core/domain 규칙과 view 렌더링을 조합해 정적 HTML 아카이브를 생성한다.

책임 분리:
- `core/`: frontmatter parsing, entry loading, publish rule 같은 도메인/비즈니스 로직
- `views/`: HTML 렌더링 로직
- `scripts/`: build 실행 orchestration

기본 규칙:
- `review_status: accepted|publish|published` 인 문서만 공개용 site에 포함
- 결과물은 `site/`와 `data/index.json`에 생성
