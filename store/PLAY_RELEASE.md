# Google Play 출시 가이드 (GCFL Archive)

개발사: **주식회사 스트라토랩** · 앱 이름(BI): **GCFL Archive** · 패키지명: `kr.co.gcflarchive.app` (바꿀 수 없어요)

코드 쪽 준비는 끝나 있어요: targetSdk 36(2026-08-31부터 필수), AAB 빌드, 업로드 키 서명, Play 빌드에서 베타 업데이트 안내 끄기,
앱 안 계정 삭제 요청 경로, 개인정보처리방침. 이 문서는 **사람이 직접 해야 하는 일**을 순서대로 적었어요.

---

## 1. 업로드 키 만들기 (한 번만)

```bash
./scripts/make-upload-key.sh
```

- 저장소 루트에 `gcfl-upload-key.jks` 와 `keystore.properties` 가 생겨요. **둘 다 커밋하지 마세요** (`.gitignore` 에 있어요).
- 비밀번호 관리자 등 안전한 곳에 둘 다 백업하세요.
- Play Console에서 **Play 앱 서명**을 쓰면(기본값) 이 키는 "업로드 키"예요. 잃어버려도 Console에서 재설정을 요청할 수 있어요.

## 2. AAB 빌드

```bash
./gradlew :app:bundleRelease
# → app/build/outputs/bundle/release/app-release.aab
```

- 버전은 `gradle.properties` 의 `gcflVersion` 하나로 정해요 (1.0.28 → versionCode 10028). Play에는 같은 versionCode를 두 번 올릴 수 없어요.
- 이 AAB는 홈페이지 베타 업데이트 안내가 **꺼진** Play용이에요 (`BuildConfig.BETA_UPDATES = false`).
  Play 정책상 스토어 앱이 Play 밖에서 업데이트를 받게 하면 안 돼요.
- 홈페이지 베타 APK는 따로 만들어요: `./gradlew :app:assembleRelease -PgcflDistribution=beta`

## 3. Play Console: 앱 만들기

| 항목 | 값 |
|---|---|
| 앱 이름 | GCFL Archive |
| 기본 언어 | 한국어(ko-KR) |
| 앱 또는 게임 | 앱 |
| 무료 또는 유료 | 무료 |
| 개발자 계정 | 주식회사 스트라토랩 (조직 계정, D-U-N-S 번호 필요) |

> 조직 계정은 신원·D-U-N-S 확인에 며칠 걸릴 수 있어요. 2023년 11월 이후 만든 **개인** 계정은 프로덕션 출시 전에
> 12명 이상이 14일 동안 비공개 테스트해야 하지만, **조직** 계정은 이 조건이 없어요.

## 4. 스토어 등록정보

그래픽: `store/graphics/` (`python3 store/make_graphics.py` 로 다시 만들 수 있어요)

| 항목 | 파일·규격 |
|---|---|
| 앱 아이콘 | `icon-512.png` (512×512) |
| 그래픽 이미지 | `feature-graphic-1024x500.png` (1024×500) |
| 휴대전화 스크린샷 | 2~8장, 실제 화면 캡처 (홈·급식·시간표·지도·커뮤니티 추천). 16:9 또는 9:16, 긴 변 1080px 이상 |
| 태블릿 스크린샷 | 7인치·10인치 각각 넣으면 태블릿에도 추천돼요 (선택) |

스크린샷에는 실제 학생·선생님 이름, 학번, 메시지가 보이지 않게 해주세요 (테스트 계정·더미 데이터로 찍기).

### 한국어 (ko-KR)

**간단한 설명** (80자 이내)

```
급식, 시간표, 학교 공지, 기출문제까지. 과천외고 학교생활을 한 곳에서 확인해요.
```

**자세한 설명** (4,000자 이내)

```
GCFL Archive는 과천외국어고등학교 학생과 선생님을 위한 학교생활 앱이에요.

■ 급식
· 오늘과 이번 주 급식을 한눈에 확인해요.
· 알레르기 정보를 표시하고, 원하는 시간에 급식 알림을 받을 수 있어요.
· 홈 화면 위젯으로 앱을 열지 않아도 급식을 볼 수 있어요.

■ 시간표와 학교생활
· 내 시간표와 이동수업 장소를 확인해요.
· 선생님께 질문하고 방문을 신청하거나, 선생님이 보낸 연락을 받을 수 있어요.
· 보강·체육 장소 변경 같은 소식을 푸시 알림으로 받아요.

■ 학교 자료
· 학교 홈페이지 공지와 게시물을 빠르게 검색해요.
· 기출문제, 학습 자료, 사진첩을 볼 수 있어요.
· 등급컷 계산기로 예상 등급을 확인해요.

■ 커뮤니티와 지도
· 학교 커뮤니티에서 소식을 나누고, 학교 주변 맛집 리뷰를 지도에서 확인해요.

■ 극플드라이브
· 휴대폰의 파일을 올려 학교 PC에서 바로 출력해요.

학교 계정(스투케어)으로 로그인해서 써요.
화면 모드(라이트·다크·시스템)와 한국어·영어를 지원해요.

GCFL Archive는 주식회사 스트라토랩이 운영하며, 과천외국어고등학교 또는 교육 당국이 직접 운영하는 앱이 아닙니다.
급식 정보는 교육행정정보시스템(NEIS) 오픈API를 이용합니다.

문의: ddagebi07@gcflarchive.co.kr
```

### English (en-US) — 번역 추가 시

**Short description**

```
Meals, timetable, school notices and past exams for GCFL students in one app.
```

**Full description**

```
GCFL Archive is a school-life app for students and teachers of Gwacheon Foreign Language High School.

■ Meals — today's and this week's menu, allergy info, meal reminders and a home-screen widget.
■ Timetable & school life — your timetable and classrooms, questions and visit requests to teachers, push notices for cover lessons and PE location changes.
■ School resources — search school notices, past exams, study materials and photo albums; estimate grade cut-offs.
■ Community & map — share news and find restaurant reviews around the school.
■ GCFL Drive — upload a file from your phone and print it on a school PC.

Sign in with your school (STUCARE) account. Light/dark mode and Korean/English are supported.

GCFL Archive is operated by StratoLab Inc. It is not an official app of Gwacheon Foreign Language High School or any education authority. Meal data comes from the NEIS Open API.

Contact: ddagebi07@gcflarchive.co.kr
```

| 항목 | 값 |
|---|---|
| 앱 카테고리 | 교육 |
| 태그 | 학교, 급식, 시간표 |
| 이메일 | ddagebi07@gcflarchive.co.kr |
| 웹사이트 | https://gcflarchive.co.kr |
| 개인정보처리방침 | https://gcflarchive.co.kr/privacy |

## 5. 앱 콘텐츠 (정책 선언)

### 개인정보처리방침
`https://gcflarchive.co.kr/privacy`

### 앱 액세스 권한 → "모든 기능 또는 일부 기능이 제한됨" (로그인해야 앱을 쓸 수 있어요)
심사자가 로그인할 수 있는 **심사 전용 특수 계정**을 새로 만들어 적어주세요.

1. 관리자 > 권한·차단·점검 > 특수 사용자 계정에서 새 계정(60000~99999, 예: 심사용 번호 하나)을 만들어요. 이름은 "Google Play 심사".
2. Play Console에 적을 내용:
   - 안내: "앱을 열면 나오는 로그인 화면의 학번 칸에 아래 계정 번호를, 비밀번호 칸에 비밀번호를 입력하세요. 처음 로그인하면 개인정보 동의 화면이 나와요."
   - 사용자 이름: 만든 계정 번호 / 비밀번호: 만든 비밀번호
   - (60000~99999 번호는 자동으로 특수 계정 로그인으로 처리돼요: `AuthApi.kt`)
3. 이미 쓰고 있는 계정이나 다른 사람의 계정은 쓰지 마세요. 심사가 끝나도 계정을 지우지 마세요 (업데이트마다 다시 심사해요).

### 광고 → "아니요, 광고가 없습니다"

### 콘텐츠 등급 (IARC 설문)
| 질문 | 답 |
|---|---|
| 카테고리 | 기타 앱 (참고, 뉴스, 교육 등) |
| 폭력·성적 콘텐츠·욕설·약물·도박 | 아니요 |
| 사용자 간 상호작용·콘텐츠 공유 | **예** (커뮤니티 글·댓글, 지도 리뷰, 학생·교사 메시지) |
| 사용자 위치 공유 | 아니요 |
| 디지털 상품 구매 | 아니요 |
| 웹 브라우저·검색 엔진인가요 | 아니요 |

예상 결과: 전체이용가~12세 수준 (사용자 상호작용 표시 포함).

### 타겟층 및 콘텐츠
- 대상 연령: **16~17세, 18세 이상** (고등학생·교직원). 13세 미만은 고르지 마세요 (고르면 가족 정책 대상이 돼요).
- "아동의 관심을 끌 수 있는 앱인가요?" → 아니요

### 데이터 보안 (Data safety)

| 질문 | 답 |
|---|---|
| 데이터를 수집하거나 공유하나요? | 수집함: 예 / 공유함: **아니요** (FCM 푸시 전달은 서비스 제공업체 처리라 '공유'가 아니에요) |
| 전송 중 암호화 | 예 (HTTPS) |
| 삭제 요청 방법 제공 | 예 → 계정 삭제 URL: `https://gcflarchive.co.kr/account-deletion` |
| 계정 생성 | "사용자 이름과 비밀번호" + "기타(학교 계정)" — 계정은 학교(스투케어)·관리자가 만들고, 앱에서 새로 만들지 않아요 |

수집하는 데이터 (모두 "수집", "공유 안 함", 처리는 "임시 아님"):

| 데이터 유형 | 항목 | 필수/선택 | 목적 |
|---|---|---|---|
| 개인 정보 | 이름 (교사, 방문 신청 시 학생) | 선택 | 앱 기능, 계정 관리 |
| 개인 정보 | 이메일 주소 (교사) | 선택 | 계정 관리, 개발자 커뮤니케이션 |
| 개인 정보 | 사용자 ID (학번·아이디) | 필수 | 앱 기능, 계정 관리, 사기 방지·보안 |
| 메시지 | 기타 인앱 메시지 (학생·교사 대화) | 선택 | 앱 기능 |
| 사진 및 동영상 | 사진 (커뮤니티 사진) | 선택 | 앱 기능 |
| 파일 및 문서 | 파일 및 문서 (극플드라이브·첨부파일) | 선택 | 앱 기능 |
| 앱 활동 | 기타 사용자 제작 콘텐츠 (글·댓글·리뷰·설문 응답) | 선택 | 앱 기능 |
| 앱 활동 | 앱 상호작용 (자료 열람·다운로드 기록) | 필수 | 사기 방지·보안 |
| 기기 또는 기타 ID | 기기 ID (푸시 토큰) | 선택 | 앱 기능 (알림) |

수집하지 않음: 위치, 금융 정보, 건강(알레르기는 기기에만 저장), 연락처, 캘린더, 오디오, 웹 기록, 비정상 종료 로그·진단, 광고 ID.

> 앱이나 서버에 새로 데이터를 저장하는 기능을 넣으면 이 표, 서버의 `privacy.html`, `account-deletion.html`,
> `services/account_deletion.py` 를 같이 고쳐 주세요.

### 그 밖의 선언
| 항목 | 답 |
|---|---|
| 뉴스 앱 | 아니요 |
| 정부 앱 | 아니요 (학교·교육 당국이 운영하는 앱이 아님) |
| 금융 기능 | 없음 |
| 건강 앱 | 아니요 |
| 포그라운드 서비스 권한 | 해당 없음 (WorkManager 기본 서비스만, 유형별 권한 없음) |
| 정확한 알람 권한 | 쓰지 않음 |

## 6. 테스트와 출시

1. **내부 테스트** 트랙에 AAB를 올리고 테스터(본인·운영진 이메일)를 추가해요. Play에서 설치해 확인:
   로그인, 급식 위젯, 푸시 알림(FCM: `app/google-services.json` 을 넣고 빌드했는지), 계정 삭제 요청 링크, 다크 모드, 언어 바꾸기.
2. FCM 푸시: Play 앱 서명을 쓰면 **앱 서명 키의 SHA-1/SHA-256**이 바뀌어요. Firebase 콘솔 프로젝트 설정에
   Play Console > 앱 무결성에 보이는 앱 서명 키 지문을 추가해주세요 (FCM 자체는 지문 없이도 되지만, 나중에 다른 Firebase 기능을 쓰면 필요해요).
3. 앱 링크(gcflarchive.co.kr/search, /community): Play 앱 서명 키 SHA-256으로 서버에 `/.well-known/assetlinks.json` 을
   두면 링크가 브라우저 선택 없이 바로 앱으로 열려요 (선택).
4. 문제가 없으면 **프로덕션** 트랙으로 승격하고 국가는 대한민국을 고르세요. 첫 심사는 며칠 걸릴 수 있어요.

## 7. 업데이트할 때마다

1. `gradle.properties` 의 `gcflVersion` 을 0.0.1 올리고 (iOS: `iosApp/project.yml`, `SettingsScreen.kt` 의 `APP_VERSION`, core `Config.kt` 의 `USER_AGENT` 도)
2. `./gradlew :app:bundleRelease` → Play Console 새 버전에 올리기
3. 데이터 수집이 바뀌었으면 데이터 보안 양식도 다시 제출
