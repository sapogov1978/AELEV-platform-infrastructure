#!/bin/sh
set -eu

file_provision_error() {
  printf '%s\n' "$1" >&2
  exit 1
}

policy_json_whitespace() {
  while [ -n "$policy_json_remaining" ]; do
    policy_json_character=${policy_json_remaining%"${policy_json_remaining#?}"}
    case "$policy_json_character" in
      ' '|"$policy_json_tab"|"$policy_json_cr"|"$policy_json_lf") policy_json_remaining=${policy_json_remaining#?} ;;
      *) break ;;
    esac
  done
}

policy_json_literal() {
  policy_json_whitespace
  case "$policy_json_remaining" in
    "$1"*) policy_json_remaining=${policy_json_remaining#"$1"} ;;
    *) return 1 ;;
  esac
}

policy_json_string() {
  policy_json_whitespace
  case "$policy_json_remaining" in
    \"*) policy_json_remaining=${policy_json_remaining#?} ;;
    *) return 1 ;;
  esac
  while [ -n "$policy_json_remaining" ]; do
    policy_json_character=${policy_json_remaining%"${policy_json_remaining#?}"}
    policy_json_remaining=${policy_json_remaining#?}
    case "$policy_json_character" in
      '"') return 0 ;;
      '\')
        [ -n "$policy_json_remaining" ] || return 1
        policy_json_escape=${policy_json_remaining%"${policy_json_remaining#?}"}
        policy_json_remaining=${policy_json_remaining#?}
        case "$policy_json_escape" in
          '"'|'\'|'/'|b|f|n|r|t) ;;
          u)
            policy_json_hex=${policy_json_remaining%"${policy_json_remaining#????}"}
            [ "${#policy_json_hex}" -eq 4 ] || return 1
            case "$policy_json_hex" in *[!0-9A-Fa-f]*) return 1 ;; esac
            policy_json_remaining=${policy_json_remaining#????}
            ;;
          *) return 1 ;;
        esac
        ;;
      *)
        case "$policy_json_character" in
          [\ -~]) ;;
          *) return 1 ;;
        esac
        ;;
    esac
  done
  return 1
}

policy_response_is_absent() {
  policy_json_stdout=$1
  policy_json_stderr=$2
  policy_json_size=$(wc -c < "$policy_json_stdout" 2>/dev/null) || return 1
  [ "$policy_json_size" -gt 0 ] && [ "$policy_json_size" -le 4096 ] || return 1
  policy_json_size=$(wc -c < "$policy_json_stderr" 2>/dev/null) || return 1
  [ "$policy_json_size" -le 4096 ] || return 1
  # Check raw bytes before command substitution can discard NUL or final LF.
  (set -C; LC_ALL=C tr -d '\011\012\015\040-\176' < "$policy_json_stdout" > "$policy_json_stdout.rejected" 2>/dev/null) || return 1
  [ ! -s "$policy_json_stdout.rejected" ] || return 1
  (set -C; LC_ALL=C tr -d '\011\012\015\040' < "$policy_json_stderr" > "$policy_json_stderr.rejected" 2>/dev/null) || return 1
  [ ! -s "$policy_json_stderr.rejected" ] || return 1
  policy_json_remaining=$(cat "$policy_json_stdout" 2>/dev/null) || return 1
  policy_json_tab=$(printf '\t')
  policy_json_cr=$(printf '\r')
  policy_json_lf='
'
  # Pinned mc/madmin fatal schema: every key, boundary and static value is
  # checked. Only the three diagnostic metadata values are JSON string lexemes.
  for policy_json_token in '{' '"status"' ':' '"error"' ',' '"error"' ':' '{' \
    '"message"' ':' '"Unable to make user/group policy association"' ',' \
    '"cause"' ':' '{' '"message"' ':' \
    '"The canned policy does not exist. (Specified canned policy does not exist)"' ',' \
    '"error"' ':' '{' '"Code"' ':' '"XMinioAdminNoSuchPolicy"' ',' \
    '"Message"' ':' '"The canned policy does not exist. (Specified canned policy does not exist)"' ',' \
    '"BucketName"' ':' '""' ',' '"Key"' ':' '""' ',' '"RequestID"' ':'; do
    policy_json_literal "$policy_json_token" || return 1
  done
  policy_json_string || return 1
  for policy_json_token in ',' '"HostID"' ':'; do policy_json_literal "$policy_json_token" || return 1; done
  policy_json_string || return 1
  for policy_json_token in ',' '"Region"' ':'; do policy_json_literal "$policy_json_token" || return 1; done
  policy_json_string || return 1
  for policy_json_token in '}' '}' ',' '"type"' ':' '"fatal"' '}' '}'; do
    policy_json_literal "$policy_json_token" || return 1
  done
  policy_json_whitespace
  [ -z "$policy_json_remaining" ]
}

attach_policy_with_visibility_retry() (
  set +x
  umask 077
  LC_ALL=C
  export LC_ALL
  policy_attach_name=$1
  policy_attach_user=$2
  # A legacy password is no longer needed after user-add; never pass it to the
  # new attach children. The caller's compatibility branch remains unchanged.
  unset AELEV_INFRASTRUCTURE_MINIO_PROVISION_SECRET_KEY
  unset policy_json_remaining policy_json_character policy_json_escape policy_json_hex
  policy_attach_directory=$MC_CONFIG_DIR/policy-attach-retry
  if [ -L "$MC_CONFIG_DIR" ] || [ ! -d "$MC_CONFIG_DIR" ] || [ -e "$policy_attach_directory" ] || [ -L "$policy_attach_directory" ]; then
    file_provision_error MINIO_PROVISION_POLICY_DIAGNOSTIC_INVALID
  fi
  mkdir "$policy_attach_directory" 2>/dev/null || file_provision_error MINIO_PROVISION_POLICY_DIAGNOSTIC_INVALID
  chmod 0700 "$policy_attach_directory" 2>/dev/null || file_provision_error MINIO_PROVISION_POLICY_DIAGNOSTIC_INVALID
  policy_attach_attempt=1
  policy_attach_delay=1
  while [ "$policy_attach_attempt" -le 5 ]; do
    policy_attach_stdout=$policy_attach_directory/attempt-$policy_attach_attempt.stdout
    policy_attach_stderr=$policy_attach_directory/attempt-$policy_attach_attempt.stderr
    if (set -C; timeout --kill-after=1s 5s mc --json --no-color admin policy attach infrastructure \
      "$policy_attach_name" --user "$policy_attach_user" > "$policy_attach_stdout" 2> "$policy_attach_stderr"); then
      return 0
    else
      policy_attach_status=$?
    fi
    if [ "$policy_attach_status" -ne 1 ] || ! policy_response_is_absent "$policy_attach_stdout" "$policy_attach_stderr"; then
      file_provision_error MINIO_PROVISION_POLICY_ATTACH_FAILED
    fi
    if [ "$policy_attach_attempt" -eq 5 ]; then
      file_provision_error MINIO_PROVISION_POLICY_VISIBILITY_EXHAUSTED
    fi
    sleep "$policy_attach_delay" || file_provision_error MINIO_PROVISION_POLICY_ATTACH_FAILED
    policy_attach_attempt=$((policy_attach_attempt + 1))
    policy_attach_delay=$((policy_attach_delay * 2))
  done
)

read_file_credential() {
  credential_path=$1
  case "$credential_path" in
    /*) ;;
    *) file_provision_error MINIO_PROVISION_CREDENTIAL_FILE_INVALID ;;
  esac
  if [ ! -f "$credential_path" ] || [ -L "$credential_path" ] || [ ! -r "$credential_path" ] || [ ! -s "$credential_path" ]; then
    file_provision_error MINIO_PROVISION_CREDENTIAL_FILE_INVALID
  fi
  credential_size=$(LC_ALL=C wc -c < "$credential_path" 2>/dev/null) || file_provision_error MINIO_PROVISION_CREDENTIAL_FILE_INVALID
  if [ "$credential_size" -gt 4096 ]; then
    file_provision_error MINIO_PROVISION_CREDENTIAL_LINE_INVALID
  fi
  # Check bytes before shell command substitution could discard a NUL or final LF.
  credential_lines=$(LC_ALL=C tr -cd '\n' < "$credential_path" 2>/dev/null | wc -c) || file_provision_error MINIO_PROVISION_CREDENTIAL_FILE_INVALID
  credential_printable=$(LC_ALL=C tr -cd '\040-\176' < "$credential_path" 2>/dev/null | wc -c) || file_provision_error MINIO_PROVISION_CREDENTIAL_FILE_INVALID
  if [ "$credential_lines" -gt 1 ] || [ "$credential_size" -ne "$((credential_printable + credential_lines))" ]; then
    file_provision_error MINIO_PROVISION_CREDENTIAL_LINE_INVALID
  fi
  credential_value=$(cat "$credential_path" 2>/dev/null) || file_provision_error MINIO_PROVISION_CREDENTIAL_FILE_INVALID
  credential_newline='
'
  case "$credential_value" in
    *"$credential_newline"*) file_provision_error MINIO_PROVISION_CREDENTIAL_LINE_INVALID ;;
  esac
  credential_decoded_size=$(printf '%s' "$credential_value" | wc -c) || file_provision_error MINIO_PROVISION_CREDENTIAL_FILE_INVALID
  if [ "$credential_decoded_size" -eq 0 ] || [ "$credential_decoded_size" -gt 4095 ] || [ "$credential_decoded_size" -ne "$credential_printable" ]; then
    file_provision_error MINIO_PROVISION_CREDENTIAL_LINE_INVALID
  fi
}

file_mc() {
  if ! mc "$@" > "$file_diagnostic" 2>&1; then
    file_provision_error MINIO_PROVISION_MC_FAILED
  fi
}

provision_bucket_from_files() {
  set +x
  : "${AELEV_INFRASTRUCTURE_MINIO_ENDPOINT:?set the MinIO endpoint}"
  : "${AELEV_INFRASTRUCTURE_MINIO_PROVISION_BUCKET:?set the bucket to provision}"
  : "${AELEV_INFRASTRUCTURE_MINIO_PROVISION_POLICY:?set the provisioned policy name}"
  : "${MC_CONFIG_DIR:?set the temporary mc configuration directory}"
  : "${AELEV_INFRASTRUCTURE_MINIO_PROVISION_ACCESS_KEY_FILE:?set both provisioned credential files}"
  : "${AELEV_INFRASTRUCTURE_MINIO_PROVISION_SECRET_KEY_FILE:?set both provisioned credential files}"
  if [ -n "${AELEV_INFRASTRUCTURE_MINIO_PROVISION_ACCESS_KEY:-}" ] || [ -n "${AELEV_INFRASTRUCTURE_MINIO_PROVISION_SECRET_KEY:-}" ]; then
    file_provision_error MINIO_PROVISION_CREDENTIAL_MODE_AMBIGUOUS
  fi
  # Do not assign file bytes to inherited/exported inline credential variables.
  unset AELEV_INFRASTRUCTURE_MINIO_PROVISION_ACCESS_KEY AELEV_INFRASTRUCTURE_MINIO_PROVISION_SECRET_KEY
  unset credential_value file_root_user file_root_password file_access_key file_secret_key
  read_file_credential /run/secrets/minio-root-user
  file_root_user=$credential_value
  read_file_credential /run/secrets/minio-root-password
  file_root_password=$credential_value
  read_file_credential "$AELEV_INFRASTRUCTURE_MINIO_PROVISION_ACCESS_KEY_FILE"
  file_access_key=$credential_value
  read_file_credential "$AELEV_INFRASTRUCTURE_MINIO_PROVISION_SECRET_KEY_FILE"
  file_secret_key=$credential_value
  unset credential_value
  file_ca=/run/secrets/minio-ca.crt
  if [ ! -f "$file_ca" ] || [ ! -r "$file_ca" ] || [ ! -s "$file_ca" ] || [ -L "$MC_CONFIG_DIR" ]; then
    file_provision_error MINIO_PROVISION_PRIVATE_CONFIGURATION_INVALID
  fi
  umask 077
  mkdir -p "$MC_CONFIG_DIR/certs/CAs" || file_provision_error MINIO_PROVISION_PRIVATE_CONFIGURATION_INVALID
  chmod 0700 "$MC_CONFIG_DIR" "$MC_CONFIG_DIR/certs" "$MC_CONFIG_DIR/certs/CAs" 2>/dev/null || file_provision_error MINIO_PROVISION_PRIVATE_CONFIGURATION_INVALID
  cp "$file_ca" "$MC_CONFIG_DIR/certs/CAs/aelev-minio-ca.crt" 2>/dev/null || file_provision_error MINIO_PROVISION_PRIVATE_CONFIGURATION_INVALID
  file_diagnostic=$MC_CONFIG_DIR/provision-file.log
  if [ -L "$file_diagnostic" ]; then
    file_provision_error MINIO_PROVISION_PRIVATE_CONFIGURATION_INVALID
  fi
  : > "$file_diagnostic"
  chmod 0600 "$file_diagnostic" 2>/dev/null || file_provision_error MINIO_PROVISION_PRIVATE_CONFIGURATION_INVALID
  # Pinned mc reads two lines from non-TTY stdin; neither password enters argv/env.
  if ! printf '%s\n%s\n' "$file_root_user" "$file_root_password" | mc alias set infrastructure "$AELEV_INFRASTRUCTURE_MINIO_ENDPOINT" > "$file_diagnostic" 2>&1; then
    file_provision_error MINIO_PROVISION_ALIAS_FAILED
  fi
  unset file_root_user file_root_password
  file_mc mb --ignore-existing "infrastructure/$AELEV_INFRASTRUCTURE_MINIO_PROVISION_BUCKET"
  file_mc version enable "infrastructure/$AELEV_INFRASTRUCTURE_MINIO_PROVISION_BUCKET"
  if ! printf '%s\n%s\n' "$file_access_key" "$file_secret_key" | mc admin user add infrastructure > "$file_diagnostic" 2>&1; then
    file_provision_error MINIO_PROVISION_USER_FAILED
  fi
  unset file_secret_key
  file_policy=$MC_CONFIG_DIR/policy.json
  cat > "$file_policy" <<EOF
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:GetBucketLocation", "s3:ListBucket", "s3:ListBucketVersions"],
      "Resource": ["arn:aws:s3:::$AELEV_INFRASTRUCTURE_MINIO_PROVISION_BUCKET"]
    },
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:PutObject", "s3:DeleteObject", "s3:DeleteObjectVersion"],
      "Resource": ["arn:aws:s3:::$AELEV_INFRASTRUCTURE_MINIO_PROVISION_BUCKET/*"]
    }
  ]
}
EOF
  file_mc admin policy create infrastructure "$AELEV_INFRASTRUCTURE_MINIO_PROVISION_POLICY" "$file_policy"
  # Access key is the public username; passwords are never command arguments.
  attach_policy_with_visibility_retry "$AELEV_INFRASTRUCTURE_MINIO_PROVISION_POLICY" "$file_access_key"
  unset file_access_key
}

if [ "${AELEV_INFRASTRUCTURE_MINIO_PROVISION_ACCESS_KEY_FILE+x}" = x ] || [ "${AELEV_INFRASTRUCTURE_MINIO_PROVISION_SECRET_KEY_FILE+x}" = x ]; then
  provision_bucket_from_files
  exit 0
fi

: "${AELEV_INFRASTRUCTURE_MINIO_ENDPOINT:?set the MinIO endpoint}"
: "${AELEV_INFRASTRUCTURE_MINIO_PROVISION_BUCKET:?set the bucket to provision}"
: "${AELEV_INFRASTRUCTURE_MINIO_PROVISION_ACCESS_KEY:?set the provisioned access key}"
: "${AELEV_INFRASTRUCTURE_MINIO_PROVISION_SECRET_KEY:?set the provisioned secret key}"
: "${AELEV_INFRASTRUCTURE_MINIO_PROVISION_POLICY:?set the provisioned policy name}"
: "${MC_CONFIG_DIR:?set the temporary mc configuration directory}"

root_user_file=/run/secrets/minio-root-user
root_password_file=/run/secrets/minio-root-password
ca_file=/run/secrets/minio-ca.crt

for secret_file in "$root_user_file" "$root_password_file" "$ca_file"; do
  if [ ! -r "$secret_file" ] || [ ! -s "$secret_file" ]; then
    echo "required MinIO secret file is missing, empty, or unreadable: $secret_file" >&2
    exit 1
  fi
done

root_user=$(cat "$root_user_file")
root_password=$(cat "$root_password_file")
mkdir -p "$MC_CONFIG_DIR/certs/CAs"
cp "$ca_file" "$MC_CONFIG_DIR/certs/CAs/aelev-minio-ca.crt"

mc alias set infrastructure "$AELEV_INFRASTRUCTURE_MINIO_ENDPOINT" \
  "$root_user" \
  "$root_password" >/dev/null
unset root_user root_password
mc mb --ignore-existing "infrastructure/$AELEV_INFRASTRUCTURE_MINIO_PROVISION_BUCKET" >/dev/null
mc version enable "infrastructure/$AELEV_INFRASTRUCTURE_MINIO_PROVISION_BUCKET" >/dev/null
mc admin user add infrastructure \
  "$AELEV_INFRASTRUCTURE_MINIO_PROVISION_ACCESS_KEY" \
  "$AELEV_INFRASTRUCTURE_MINIO_PROVISION_SECRET_KEY" >/dev/null || true

cat > /tmp/policy.json <<EOF
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:GetBucketLocation", "s3:ListBucket", "s3:ListBucketVersions"],
      "Resource": ["arn:aws:s3:::$AELEV_INFRASTRUCTURE_MINIO_PROVISION_BUCKET"]
    },
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:PutObject", "s3:DeleteObject", "s3:DeleteObjectVersion"],
      "Resource": ["arn:aws:s3:::$AELEV_INFRASTRUCTURE_MINIO_PROVISION_BUCKET/*"]
    }
  ]
}
EOF

mc admin policy create infrastructure \
  "$AELEV_INFRASTRUCTURE_MINIO_PROVISION_POLICY" /tmp/policy.json >/dev/null
attach_policy_with_visibility_retry "$AELEV_INFRASTRUCTURE_MINIO_PROVISION_POLICY" \
  "$AELEV_INFRASTRUCTURE_MINIO_PROVISION_ACCESS_KEY"
