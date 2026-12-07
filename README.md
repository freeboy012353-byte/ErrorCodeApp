# 장애코드 조회 시스템 V1.0

## 1. 설치 전 확인
이 ZIP을 풀면 ErrorCodeApp 폴더가 나옵니다. 원본 Excel 사본이 포함되어 있습니다. 외부 공개 승인을 받기 전에는 GitHub에 올리지 마세요. 로그인 없는 공개 정적 웹앱은 URL을 아는 누구나 접근할 수 있고 Excel도 다운로드할 수 있습니다. noindex와 robots.txt는 보안 기능이 아닙니다. GitHub Pages의 무료 공개 저장소 방식은 공개가 허용되는 경우에만 사용하세요. 실제 호스팅 요금 및 이용약관은 배포 시 확인하세요.

현재 패키지는 외부 라이브러리 다운로드가 차단되어 SheetJS 대신 내장 XLSX 읽기 모듈을 기본 사용합니다. SheetJS 필수 적용 방법은 lib/README.md 참고. 최신 브라우저의 DecompressionStream(deflate-raw), IndexedDB, Web Crypto 지원이 필요합니다. 실기기 및 브라우저 통합 검증은 아직 완료되지 않았습니다.

## 2. GitHub Pages 배포
1. https://github.com 에 로그인하고 New repository를 선택합니다.
2. 저장소 이름을 ErrorCodeApp으로 지정합니다. 외부 공개 승인 후 Public을 선택합니다.
3. Add file > Upload files로 압축을 푼 ErrorCodeApp 폴더 **내부 파일 및 하위 폴더**를 저장소 최상위에 올립니다. index.html이 최상위에 있어야 합니다. Commit changes를 선택합니다.
4. Settings > Pages > Build and deployment에서 Deploy from a branch, main, /(root)를 선택하고 Save 합니다.
5. Pages에 표시된 실제 URL을 확인하고 Enforce HTTPS를 활성화합니다. 예시 주소는 https://계정명.github.io/ErrorCodeApp/ 입니다(실제 주소 아님).
6. 스마트폰에서 URL을 열어 데이터 로딩 완료를 확인합니다. 2DA1을 조회해 LINE 1번, CELL 10인지 확인합니다. 비행기 모드에서 다시 실행하여 조회를 확인한 뒤 배포하세요.
7. URL을 사내 메일 또는 메신저로 공유합니다. Edge/Chrome의 페이지 공유 또는 주소창 QR 코드 만들기 기능으로 QR을 생성하고 실제 휴대폰으로 스캔해 확인합니다. 실제 URL 확정 전에는 QR을 만들지 않습니다.

## 3. 스마트폰 설치
- Android Chrome: URL 접속 > 메뉴(⋮) > 홈 화면에 추가 또는 앱 설치. 설치 후 아이콘 실행.
- iPhone Safari: URL 접속 > 공유 > 홈 화면에 추가 > 추가. 메뉴 이름은 OS 버전에 따라 다를 수 있습니다.
- 최초 온라인 실행에서 데이터 로딩 완료 후 페이지를 한 번 다시 열고 오프라인 테스트를 수행합니다. 브라우저 저장소 삭제 또는 OS의 저장 공간 정리 시 다시 온라인 접속해야 합니다. 최초 접속부터 인터넷이 없으면 앱 자체가 아직 없으므로 브라우저 오류가 나타날 수 있습니다.

## 4. 사용법
4칸에 HEX 문자 0~9, A~F를 입력하고 조회를 누릅니다. 소문자는 대문자로 바뀝니다. 4자리 붙여넣기도 지원합니다. 초기화는 입력과 결과를 지웁니다. MODULE은 항상 표시하며 CELL 변수 코드만 발생 CELL을 표시합니다. 긴 조치 사항은 세로 스크롤합니다. 기타/특이사항은 표시하지 않습니다.

## 5. Excel 업데이트 (관리자)
1. 기존 파일을 동일 양식으로 수정하고 저장합니다. 시트명 ErrorCode, 헤더 및 열 순서를 유지합니다. 수식은 Excel에서 계산하고 저장합니다.
2. 파일 이름을 ErrorCodeList.xlsx로 변경하여 data 폴더의 파일을 교체합니다.
3. Windows PowerShell에서 프로젝트 폴더로 이동하여 `(Get-FileHash .\data\ErrorCodeList.xlsx -Algorithm SHA256).Hash.ToLower()` 를 실행합니다.
4. version.json을 메모장으로 열어 version을 새로운 값(예: V2.1)으로 바꾸고 sha256을 위 64자리 결과로 교체합니다. JSON 따옴표를 유지합니다.
5. 두 파일을 같은 GitHub 커밋에 업로드합니다. 버전 값은 매번 변경해야 합니다. 배포 완료 후 온라인으로 앱을 열어 DATA 버전과 조회 결과를 확인합니다.
6. 새 파일 검증 실패 시 앱은 기존 IndexedDB 데이터를 유지합니다. 오류 원인을 수정하고 새로운 버전으로 다시 배포합니다.

## 6. 유지보수
index.html: 화면 구조, css/style.css: 색상/간격, js/app.js: 입력/출력 및 갱신, js/excel-loader.js: XLSX 처리, js/search.js: 검색, js/storage.js: IndexedDB, sw.js: 오프라인 앱 캐시. 앱 소스를 변경할 때 sw.js CACHE 이름을 새 값으로 변경합니다. Excel만 교체할 때는 변경 불필요합니다. HTML을 파일 탐색기에서 직접 열면 모듈 및 보안 기능이 제한되므로 HTTPS 정적 호스팅에서 사용하세요.

## 7. 검증 상태
상세 결과는 docs/검증보고서.md 참고. 검색 엔진은 실제 원본에서 독립 추출한 데이터로 검증했습니다. 브라우저 실행은 환경 정책으로 차단되어 미검증입니다. 배포 전 실기기 테스트 필수입니다.

검색 테스트 재현: `python tests/extract-test-data.py test-data.json` 후 `node tests/search-test.js test-data.json` 실행. test-data.json은 배포하지 마세요. Python과 Node는 개발 검증용이며 운영에는 필요하지 않습니다.
