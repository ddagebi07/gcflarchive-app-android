# GCFL 아카이브 앱 (Android 학생용 `app` · 관리자용 `admin` · iPhone/iPad 학생용 `iosApp`)

`gcflarchive.co.kr` 서비스의 Kotlin 네이티브 앱입니다. **WebView 화면이 없습니다** — 모든 페이지를 서버 API로 직접
그리고, 네이티브 화면이 없는 사이트 주소(예: 미니서비스)만 브라우저로 엽니다(`util/Links.kt`, `NativePages`).

## 주요 기능

| 기능 | 구현 |
|---|---|
| 기출/PDF/사진/영상 아카이브 | 웹 페이지(`past-exams` / `documents` / `photo` / `video`)를 KRDS 스타일 그대로 **네이티브 화면**으로 다시 만들었습니다 (`library/`). 같은 API를 쓰고, 웹과 같은 필터·정렬 규칙(`LibraryModels.kt`)으로 기기에서 걸러 줍니다. **기출**: 연도·학년·학과·시험 구분·과목 복수 선택 필터, ★즐겨찾기, 정답지, 등급컷 표, 극플드라이브에 담기, 정답지 포함 여부 선택. **PDF 자료실**: 분류 탭(건수 표시), 5가지 정렬. **사진**: 앨범 그리드(로그인 필요), 앨범 열기. **영상**: 썸네일 카드, 유튜브 앱으로 재생. PDF는 서버의 워터마크 페이지 이미지 API(`/api/pdf-viewer`)를 쓰는 앱 내 뷰어로 열립니다(핀치 줌·더블탭). 런처 아이콘을 길게 누르면 `기출 아카이브`, `오늘 급식`, `극플드라이브` 바로가기도 나옵니다. |
| 통합검색 (학교 홈페이지 자료) | 하단 **통합검색** 탭. `/api/archive/search`를 직접 호출해 검색어·게시판·첨부파일 여부·관련도/최신순으로 검색하고, 스크롤하면 다음 페이지를 불러옵니다. 게시판·정렬은 드롭다운으로 고릅니다. 게시물을 누르면 본문, 첨부파일(내려받기 + **미리보기**: PDF 쪽 이미지·그림·글은 앱 안에서, 한글 파일은 사이트 뷰어로 — 워터마크 없음, 서버 `/api/archive/preview`), 이전/다음 글, 원문 링크가 나옵니다. **공유**하면 학교 홈페이지 주소 대신 아카이브 주소(`/search?s=게시판:번호`)를 보내고, 앱이 이 링크를 받으면 바로 그 글을 엽니다. 로그인 없이 쓸 수 있습니다. |
| 커뮤니티 | `community/`(학생 앱·iPhone/iPad 공통): 게시판형 교내 커뮤니티. 게시판·정렬(최신·추천) 드롭다운, 검색, 글쓰기·고치기·지우기, 댓글, **추천만**(비추천 없음), 신고(사유 선택, 일정 횟수가 쌓이면 관리자가 검토할 때까지 숨김), 금칙어가 있으면 서버가 어떤 표현인지 알려 줍니다. 글쓴이는 지도 후기와 같은 닉네임으로 보이고, 익명 글쓰기는 서버 운영 설정과 게시판 설정을 모두 켜야 나타납니다. 모든 활동은 서버에 기록되고, 관리 앱 **콘텐츠 › 커뮤니티**(`community` 권한)에서 신고 검토·게시판 설정·금칙어·운영 설정·활동 기록을 다룹니다. |
| 더보기 · 설정 | 하단 다섯 번째 탭은 **더보기**: 앱의 모든 메뉴를 목록으로 보여 줍니다. **내 점수 기록**은 등급컷 계산기에 입력한 점수를 지문(Face ID) 확인 후 보여 주고, **설정**에는 급식 알림·계정과 함께 **앱을 열 때 생체 인증**(앱을 열거나 1분 넘게 다른 앱을 쓰다 돌아오면 잠금, 켜고 끌 때도 기기 인증)이 있습니다. |
| 극플드라이브 | 하단 **극플드라이브** 탭(`ui/DriveFragment`): 남은 용량(5개·10MB, 기출 사본 제외), 보관 기한 안내, PIN·드라이브 주소(복사·PIN 변경), 파일 올리기, 보관 중인 파일(상태·남은 기간, 다운로드·링크 공유·삭제). 다른 앱의 **공유** 버튼 → "극플드라이브에 올리기"로도 바로 올라갑니다(`ShareReceiverActivity`). |
| 등급컷 계산기 | `grade/GradeActivity`: 접속 방식 선택(학번 / 익명 학년·계열 / 4자리 코드), 원점수 동의, 과목별 점수 입력(선택과목 묶음, 제출 가능 시각, 틀린 문항 선택), 제출·수정·삭제·전체 제출, 내 점수, 과목별 등급컷(내 등급 강조), 문항별 오답률(정렬), 통계 기준(전체 / 학번 인증만), 익명 점수를 학번으로 이전. 로그인한 상태에서도 **익명으로 이용**할 수 있고(학년·계열은 학번으로 미리 선택, 사이트 로그인은 유지 — 서버의 `preferGuest`), 익명 접근 코드는 기기에 자동 저장되어 다음에 같은 익명 계정으로 이어지며 **지문(Face ID) 인증 후에만** 볼 수 있습니다. 규칙은 `GradeLogic.kt`(단위 테스트 있음). |
| 지도 아카이브 | `map/MapActivity`: OpenStreetMap 지도(osmdroid, **API 키 불필요**), **극플인의 추천**(후기가 달린 장소를 웹과 같은 업종별 색 핀 + 후기 수로 표시, 업종 칩으로 켜고 끄기, 후기 많은 순 목록 — 서버 `/api/map/reviewed-places`), 장소 검색(#해시태그 포함), 장소 상세(영업 정보·조회수), 후기 보기·쓰기(별점·해시태그·익명), 즐겨찾기, 공유 링크, 카카오맵 길찾기, 영업시간 제안, 장소 직접 등록, 최초 닉네임 설정. 웹 지도는 도메인에 묶인 카카오 JS 키를 쓰므로, 앱 검색은 서버의 `/api/map/search`·`/api/map/geocode`(카카오 로컬 REST 프록시)를 씁니다 → 서버에 **`KAKAO_REST_API_KEY`** 를 설정해야 카카오 검색·주소 변환이 됩니다(없으면 후기가 있는 장소만 검색됨). |
| 공지사항 | `notice/`: 목록(검색·중요 표시)과 본문. 게시물 본문의 HTML(공지, 학교 게시물)은 `html/HtmlBlocks`가 문단·이미지·표·영상 블록으로 나눠 네이티브 뷰로 그립니다. 본문의 사이트 링크는 해당 네이티브 화면으로 열립니다. |
| 급식 조회 | 급식 탭에서 NEIS 오픈 API를 직접 호출합니다 (`meal.html`과 같은 키·학교 코드). 월~금 주간 띠(밀어서 주 이동, 오늘은 파란 테두리), 고른 날짜를 큰 제목으로("오늘 · 10월 14일(수)"), 달력 선택, 당겨서 새로고침. |
| 급식 푸시 알림 | `WorkManager`가 매일 설정한 시간(기본 07:30)에 오늘 메뉴를 확인해 로컬 알림을 띄웁니다. 급식이 없는 날(주말·방학)은 알리지 않습니다. 더보기 › 설정에서 시간, 점심·저녁(여러 개 선택 가능), 테스트 알림. |

## 로그인 방식

서버는 Flask 세션 쿠키(`gcfl_session`)로 인증합니다. 앱은 네이티브 로그인 화면(`auth/LoginActivity`)에서 웹과 같은
API(`/api/verify-login`, 특수 계정 `/api/login-custom-account`, 교사 `/api/teacher-login`, 최초 동의 `/api/consent`)로 로그인하고
("로그인 유지" 기본 켜짐), 받은 쿠키를 앱 전체가 함께 씁니다(`CookieManager`를 쿠키 저장소로만 사용).
로그인이 안 된 상태로 공유하면 로그인 화면을 띄운 뒤 업로드를 이어서 진행합니다.

업로드 규칙은 서버(`routes/temp_share.py`)와 같습니다: PDF/HWP/HWPX/DOC(X)/PPT(X)/XLS(X)/TXT/ZIP, 합계 10MB,
5개를 넘으면 ZIP으로 묶임, 7일 보관. 허용 확장자를 바꾸면 `Config.DRIVE_ALLOWED_EXTENSIONS`도 같이 바꿔 주세요.

다운로드·업로드 요청의 User-Agent 끝에는 `GCFLArchiveApp/<버전>`이 붙습니다. 서버에서 앱 트래픽을 구분할 때 쓰면 됩니다.

## 빌드

- Android Studio에서 이 저장소 폴더를 열고 실행하거나,
- 터미널에서 `./gradlew assembleDebug` → `app/build/outputs/apk/debug/app-debug.apk`
- GitHub Actions(`.github/workflows/android.yml`)가 푸시마다 테스트·빌드·lint를 돌리고 디버그 APK를 아티팩트로 올립니다.

요구 사항: JDK 17+, Android SDK 36 (compileSdk·targetSdk 36, AGP 8.11). minSdk 26 (Android 8.0).

Play 스토어 출시: `store/PLAY_RELEASE.md` (업로드 키 `./scripts/make-upload-key.sh` → `./gradlew :app:bundleRelease`,
스토어 등록정보·데이터 보안 답변). Play 빌드는 홈페이지 베타 업데이트 안내가 꺼져 있고,
베타 APK는 `./gradlew :app:assembleRelease -PgcflDistribution=beta` 로 만들어요.
키 파일과 `keystore.properties` 는 저장소에 커밋하지 마세요 (`.gitignore`에 포함됨).

## 구조

```
app/src/main/java/kr/co/gcflarchive/app/
  Config.kt               서버 주소, NEIS 키, 업로드 규칙, 홈 바로가기 목록
  MainActivity.kt         하단 탭 (홈 / 통합검색 / 급식 / 극플드라이브 / 설정)
  ui/                     각 탭 Fragment
  auth/                   네이티브 로그인 + 개인정보 동의
  util/Links.kt           링크 라우팅(사이트 주소 → 네이티브 화면, 그 외 → 브라우저), 다운로드, 복사, 공유
  html/                   게시물 HTML → 네이티브 뷰(문단·이미지·표·영상)
  grade/                  등급컷 계산기
  map/                    지도 아카이브 (osmdroid)
  notice/                 공지사항
  share/                  공유 시트 수신 화면, 업로드 클라이언트, 극플드라이브 API·규칙
  archive/                통합검색 API 클라이언트, 검색 결과 목록, 게시물 상세 화면
  library/                기출·PDF·사진·영상 네이티브 화면, KRDS 공통 틀(LibraryListActivity, DetailSheet), PDF 뷰어
  meal/                   NEIS 조회·파싱, 알림 예약(WorkManager)
  data/                   SharedPreferences, OkHttp 클라이언트
```

## 다음 단계로 고려할 것

- **서버 발송 푸시 (FCM)**: 지금 알림은 기기에서 예약하는 로컬 알림이라 서버가 필요 없습니다. 공지 등 관리자가 보내는 푸시가
  필요해지면 Firebase 프로젝트 + 서버에 토큰 등록 API를 추가해야 합니다.
- 사진(JPG/PNG) 업로드: 현재 서버가 문서 파일만 받습니다. 서버의 허용 확장자를 늘리면 앱의 공유 필터(`AndroidManifest.xml`의 `image/*`)도 추가하세요.

## iPhone · iPad (학생용)

iOS 앱은 **Kotlin Multiplatform + Compose Multiplatform**으로 만들었습니다. 화면과 로직을 한 번만 작성해 iPhone·iPad·Android가 함께 씁니다.
기능을 고칠 때는 아래 공용 모듈만 수정하면 두 플랫폼에 모두 반영됩니다.

```
core/       화면 없는 공용 코드: 서버 API, 로그인 쿠키, 급식·기출·등급컷·드라이브·지도 규칙 (단위 테스트 39개)
student/    학생용 앱 화면 전체 (Compose): 홈·통합검색·급식·극플드라이브·설정, 기출·PDF·사진·영상·뷰어,
            등급컷 계산기, 지도, 공지사항, 로그인 → iOS용 프레임워크 "StudentKit"
  src/iosMain/     iOS 전용 부분: 공유 시트·파일 저장, 문서 선택기, Apple 지도(MapKit), 급식 로컬 알림
  src/androidMain/ Android 전용 부분: 다운로드 폴더 저장, 파일 선택, OpenStreetMap
iosApp/     Xcode 프로젝트 정의(XcodeGen `project.yml`), 앱 아이콘, Info.plist, Swift 진입점(StudentApp.swift)
```

iPad에서는 글 폭을 760dp로 맞추고, 사진은 3열·영상은 2열, 지도는 목록과 지도를 나란히 보여 줍니다. 가로 화면도 됩니다.

### Mac에서 처음 실행하기 (무료 Apple ID로 내 아이폰에 설치)

1. **Xcode** 설치 (App Store), 한 번 실행해서 추가 구성요소 설치. **JDK 17** 설치 (`brew install --cask temurin@17`).
2. **XcodeGen** 설치 후 프로젝트 생성:
   ```bash
   brew install xcodegen
   cd iosApp && xcodegen     # GCFLArchive.xcodeproj 생성 (project.yml이 바뀌면 다시 실행)
   open GCFLArchive.xcodeproj
   ```
3. Xcode ▸ Settings ▸ Accounts 에서 Apple ID 로그인 → 타깃 **Student** ▸ Signing & Capabilities ▸ Team 에 본인 선택.
   (번들 ID가 이미 쓰이고 있다는 오류가 나면 `kr.co.gcflarchive.student` 뒤에 아무 글자나 붙이세요.)
4. 아이폰을 케이블로 연결 → 위쪽에서 기기 선택 → ▶ 실행. 첫 빌드는 Kotlin 컴파일 때문에 5~10분 걸립니다.
   아이폰에서 설정 ▸ 일반 ▸ VPN 및 기기 관리 ▸ 개발자 앱 신뢰, 그리고 설정 ▸ 개인정보 보호 및 보안 ▸ 개발자 모드 켜기.
5. 시뮬레이터(iPhone/iPad)는 Apple ID 없이도 바로 실행됩니다.

빌드 오류가 날 때:

- `No such module 'FirebaseCore'` 같은 패키지 오류: `project.yml`이 바뀌었으면 `cd iosApp && xcodegen`을 다시 실행하고
  Xcode에서 File ▸ Packages ▸ Reset Package Caches → Product ▸ Clean Build Folder 후 다시 빌드하세요.
  첫 빌드 때 Firebase 패키지를 내려받느라 몇 분 걸릴 수 있어요.
- `Personal development teams … do not support the Push Notifications capability`: 무료 Apple ID로는 푸시 권한을
  서명할 수 없어요. 기본 `project.yml`은 푸시 권한이 꺼져 있으니 `xcodegen`을 다시 실행하면 돼요. 학교생활 알림은
  앱을 열 때와 백그라운드 새로 고침 때 알림함을 확인해서 보여줘요. Apple Developer Program에 가입한 뒤
  `project.yml`의 `entitlements` 네 줄 주석을 풀면 FCM 즉시 푸시를 쓸 수 있어요(PUSH_SETUP.md).

무료 Apple ID로 설치한 앱은 **7일마다** Xcode에서 다시 실행해야 합니다. Apple Developer Program(연 129,000원)에 가입하면
TestFlight로 다른 학생들에게 배포하고 App Store에 올릴 수 있습니다. 그때 `project.yml`의 `DEVELOPMENT_TEAM`에 팀 ID를 넣으면 됩니다.

컴퓨터에서 화면만 빠르게 확인하려면 `./gradlew :student:run` (데스크톱 미리보기 창)도 됩니다.

GitHub Actions의 **iOS app** 워크플로(`.github/workflows/ios.yml`)가 공용·iOS 코드가 바뀔 때마다 macOS에서 공용 테스트와
시뮬레이터용 앱 빌드(서명 없음)를 확인합니다. (비공개 저장소에서는 macOS 실행 시간이 10배로 계산됩니다.)

### 지금 iOS 판에서 다른 점

- 급식 알림: 기기 로컬 알림으로 앞으로 7일 치(학교 가는 날)를 미리 예약하고, 앱을 열 때마다 다시 채웁니다.
- 다운로드: 공유 시트가 열립니다 → "파일에 저장", AirDrop, 다른 앱에서 열기.
- 지도: Apple 지도 위에 장소 표시, 길찾기는 카카오맵 웹으로 엽니다.
- 다른 앱에서 공유 → 극플드라이브 올리기(Share Extension)와 유니버설 링크는 유료 개발자 계정이 생기면 추가할 수 있습니다.
  지금은 앱 안에서 파일을 골라 올립니다. `gcflarchive://notice-view?id=3` 같은 앱 링크는 바로 됩니다.

Android 앱(`app/`)은 기존 네이티브 화면을 그대로 씁니다. 공용 모듈이 충분히 검증되면 Android 앱도 `StudentApp()` 하나로
옮겨 두 플랫폼을 완전히 한 코드로 관리할 수 있습니다.

## 디자인 (KRDS)

색상·모서리·배지·필터 칩·버튼은 웹의 `theme-tokens.css` / `theme-board.css` 값을 그대로 옮겼습니다
(`res/values/krds_colors.xml`, `values-night/krds_colors.xml`, `themes.xml`의 `Krds` 스타일).
웹과 같은 다크 모드 토큰도 들어 있습니다.

서체는 KRDS 지정 서체인 **Pretendard GOV** 가변 폰트(`res/font/pretendard_gov_variable.ttf`, SIL OFL 1.1)를 앱 전체에 씁니다.
`res/font/pretendard_gov.xml`이 400/600/700 굵기를 `wght` 축으로 정의하고, Material 3 글자 스타일 15종도 이 서체로 바꿔 둡니다.
라이선스 고지는 `assets/licenses/PretendardGOV-OFL.txt`에 있습니다.

## 관리자 앱 (`admin/`, `kr.co.gcflarchive.admin`)

웹 관리자 페이지의 기능을 모바일에 맞게 옮긴 별도 앱입니다. 서버에 이미 있는 관리자 API만 사용하며 **서버 수정이 필요 없습니다.**

### 로그인·보안
- **관리자 인증**: 마스터 키(`X-Master-Auth-Key` 헤더로 전송) 또는 관리자 학번 로그인(`/api/verify-login` → `/api/admin-status`로 권한 확인).
  마스터 키와 세션 쿠키는 Android Keystore(AES-GCM)로 암호화해 저장하고, 설정한 서버 주소(https만 허용)로만 전송합니다.
- **재잠금**: 앱으로 돌아올 때(백그라운드 30초 초과) 또는 5분 동안 조작이 없으면 지문·얼굴·기기 잠금으로 다시 해제해야 합니다.
  기기에 화면 잠금이 없으면 다시 로그인해야 합니다.
- **권한 기반 메뉴**: `check_auth()`와 같은 규칙(마스터 키·Ultimate는 전체, 그 외는 보유 권한만). 권한이 하나도 없는 탭은 숨깁니다.
- **민감 작업 이중 확인**: 삭제·관리자 권한 변경 등은 확인 후 학번이나 "삭제"를 직접 입력해야 실행됩니다.
- 스크린샷·최근 앱 미리보기 차단(FLAG_SECURE, 설정에서 끌 수 있음), 백업 제외, 오프라인 캐시도 암호화.

### 화면
| 탭 | 내용 |
|---|---|
| ① 홈 | 서버 가동시간·가입 계정·총 문서·점검 모드, 긴급 토글(점검 모드·메인 팝업, 되돌리기 가능), 처리 대기함(지도 요청·리뷰·자동 차단 IP), 최근 이벤트 5건 |
| ② 보안·차단 | IP 차단(AUTO 배지, 스와이프 해제, 수동 추가, 자동 차단 설정: 사용 여부·기준 횟수·기준 시간·금지어 칩), 학번 차단, 차단 시도 로그 |
| ③ 콘텐츠 | 팝업 공지(기간·HTML·미리보기·새 ID·초기화), 자료(PDF/영상/호스팅 탭, 공개·인증 토글, 메타데이터 수정, 다중 선택 삭제, 간편 업로드), 정답지(40문항 그리드·서술형·PDF 미리보기), 사진첩·역할 배정, 지도 요청 승인/반려·리뷰 삭제 |
| ④ 로그·계정 | 접근·활동 로그(기간·IP/학번 검색·더 보기), 단축 링크 현황·기록, 극플드라이브 기록, 학교 IP 호출 로그, 가입 기록, CSV 내보내기(공유 시트), 관리자 계정(권한 체크리스트), 특수 계정(60000~99999), 교사 프로필 |
| ⑤ 더보기 | 등급컷 서비스(공개 조건, 등급컷 표·오답률·이미지 저장, 익명 PIN, 성적 기록·수동 입력, **시험 정책 편집**(시험명·과목 배정 규칙·선택과목 묶음·문항 수·제출 시각), 공개 조건 일괄 설정, 등급컷 직접 입력·자동 계산 복귀), 미니서비스 목록·삭제, 기출 과목·학과·면책조항, 웹 전용 도구(커스텀 탭), 앱 설정 |

공통: 전역 검색(메뉴·자료·학번·IP), 당겨서 새로고침, 오프라인이면 마지막 조회값 표시(쓰기 비활성), 공유 시트로 PDF·YouTube 링크 업로드,
홈 화면 위젯(점검 모드·차단 대역 수) 및 바로가기(점검 모드, 차단 목록), 알림 탭 시 해당 화면으로 이동(딥링크 `gcfladmin://<화면>`).

### 화면 배치 규칙 (버튼이 가려지지 않게)

- 모든 화면은 `BaseActivity.setScreen()`(로그인·잠금 화면은 `ui/kit/Insets`)으로 상태 표시줄·내비게이션 바·화면 컷아웃·키보드 영역을 피해 배치됩니다. targetSdk 35에서 Android 15는 앱을 화면 끝까지 그리므로, 레이아웃에 `fitsSystemWindows`를 쓰지 말고 이 헬퍼를 쓰세요.
- 하단 탭은 내비게이션 바 아래까지 이어지고, 키보드가 열리면 숨겨져 입력 칸에 자리를 내줍니다.
- 입력 시트(`FormSheet`)는 칸들만 스크롤되고 **취소/저장 버튼은 항상 아래에 고정**됩니다. 스크롤 높이는 키보드에 맞춰 줄어들고, 저장 시 오류가 난 칸으로 스크롤합니다.
- 목록의 + 버튼(FAB)은 스크롤하면 아이콘으로 줄어들고, 목록 끝에는 FAB만큼 여백이 있어 마지막 항목도 누를 수 있습니다. 실행 취소 스낵바는 FAB 위에 뜹니다.
- 보안 탭 제목이 길면 탭이 가로로 스크롤됩니다. 정답지 편집의 저장 바는 스크롤 영역 밖에 고정됩니다.

### 알림
지금은 **서버 푸시(FCM) 없이** 앱이 15분마다 상태를 확인해 바뀐 점을 알립니다(자동 IP 차단, 지도 요청·리뷰, 점검 모드 변경, 관리자 계정 변경).
첫 확인은 기준값만 저장하고, 실패한 조회로 기준값이 지워지지 않게 했습니다. 즉시 푸시가 필요하면 Firebase 프로젝트(`google-services.json`)와
서버에 토큰 등록·발송 코드를 추가해야 합니다.

### 앱에서 하지 않는 것 (웹에서)
대량 업로드, 크롤러(아카이브 수집 & DB 구축), 헤더 메뉴·유틸리티 사이트 편집, 학번↔접속기록 매칭, 미니서비스 등록(zip) —
더보기 탭에서 커스텀 탭으로 웹 관리자 페이지를 엽니다. 홈 화면 위젯은 상태만 보여 주고 직접 설정을 바꾸지 않습니다(생체 재잠금을 우회하지 않도록).

## 문구

앱의 모든 안내 문구는 해요체·능동형으로 쓰고, 오류에는 다음에 할 일을 함께 알려 줍니다(에러 코드는 보여 주지 않음).
대화상자의 닫는 버튼은 "닫기", 실행 버튼은 하는 일을 그대로("지우기", "옮기기") 씁니다.


### 다국어 (선생님 화면)

학교생활의 선생님 화면과 알림은 한국어·영어로 쓸 수 있어요 (설정 > 학교생활 > 화면 언어, 선생님 계정에만 보여요).
코드의 한국어 문구가 그대로 번역 키예요: Compose 화면은 `tr("보강 부탁")`(`student/.../ui/Tr.kt`), 그 밖에는 `I18n.tr(...)`(`core/.../i18n/I18n.kt`).
번역 파일은 서버(`archive_dev/i18n/<언어>.json`)에 있고 앱이 내려받아 저장해 두므로, 언어를 추가하거나 번역을 고칠 때 앱 업데이트는 필요 없어요.
새 문구를 감쌌다면 서버 저장소에서 `python scripts/i18n_check.py --app ../gcflarchive-app-android`로 빠진 번역이 없는지 확인하세요 (방법은 서버의 I18N.md).
