#!/usr/bin/env bash
# Play 스토어 업로드 키 만들기 (한 번만). 키와 비밀번호는 저장소에 절대 커밋하지 마세요 (.gitignore 에 있어요).
#
#   ./scripts/make-upload-key.sh
#
# 만든 파일: gcfl-upload-key.jks, keystore.properties (저장소 루트).
# 둘 다 비밀번호 관리자나 안전한 곳에 따로 백업하세요. 잃어버리면 Play Console 에서 업로드 키 재설정을 요청해야 해요.
set -euo pipefail
cd "$(dirname "$0")/.."

KEYSTORE=gcfl-upload-key.jks
ALIAS=upload
if [ -e "$KEYSTORE" ] || [ -e keystore.properties ]; then
  echo "$KEYSTORE 또는 keystore.properties 가 이미 있어요. 덮어쓰지 않아요." >&2
  exit 1
fi
command -v keytool >/dev/null || { echo "keytool 이 없어요. JDK 17 이상을 설치하세요." >&2; exit 1; }

read -r -s -p "키 비밀번호 (8자 이상): " PASS; echo
read -r -s -p "한 번 더: " PASS2; echo
[ "$PASS" = "$PASS2" ] || { echo "두 비밀번호가 달라요." >&2; exit 1; }
[ "${#PASS}" -ge 8 ] || { echo "8자 이상이어야 해요." >&2; exit 1; }

keytool -genkeypair -v -keystore "$KEYSTORE" -alias "$ALIAS" -keyalg RSA -keysize 4096 -validity 10000 \
  -storepass "$PASS" -keypass "$PASS" \
  -dname "CN=GCFL Archive, O=StratoLab Inc., C=KR"

umask 077
cat > keystore.properties <<PROPS
KEYSTORE_FILE=$KEYSTORE
KEYSTORE_PASSWORD=$PASS
KEY_ALIAS=$ALIAS
KEY_PASSWORD=$PASS
PROPS
echo
echo "만들었어요: $KEYSTORE, keystore.properties"
echo "이제 ./gradlew :app:bundleRelease 로 서명된 AAB 를 만들 수 있어요."
