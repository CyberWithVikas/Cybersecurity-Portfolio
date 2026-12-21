# SSH Authentication Log Analysis with SolarWinds Loggly

## Summary

On **2026-12-14**, host `parrot` recorded a failed SSH password attempt for user `admin` from `192.168.64.8`, followed **4.86 seconds later** by a successful login on the same connection.

**Assessment:** the events shown are consistent with a mistyped password followed by a correct one. They do not, on their own, indicate a brute-force attack. This assumes the source machine and the login were authorised, which the logs cannot confirm.

## Environment

| Item | Value |
|---|---|
| Log platform | SolarWinds Loggly |
| Log forwarding | rsyslog (tag `RsyslogTLS`) |
| Target host | `parrot` |
| Source IP | `192.168.64.8` (private address) |
| Account | `admin` (uid 1000) |
| Search window | Last 7 days |

## Timeline (UTC)

| Time | Process (PID) | Severity | Message |
|---|---|---|---|
| 12:49:08.391 | `unix_chkpwd` (4761) | Notice | `password check failed for user (admin)` |
| 12:49:10.088 | `sshd-session` (4757) | Informational | `Failed password for admin from 192.168.64.8 port 60453 ssh2` |
| 12:49:14.950 | `sshd-session` (4757) | Informational | `Accepted password for admin from 192.168.64.8 port 60453 ssh2` |

A `sessionAction: opened` event for `admin(uid=1000)` also appears in the results. Its timestamp is not visible in the screenshot.

## Evidence

### 1. Successful login

Query: `syslog.appName:"sshd-session"`

![Loggly results showing an accepted SSH password for admin](images/01-sshd-session-accepted.png)

### 2. Failed login

Query: `Failed password`

![Loggly results showing the failed SSH password and unix_chkpwd events](images/02-failed-password.png)

## Findings

1. **One failed attempt is visible before the success.** The matching PID (4757) and source port (60453) show both happened in one SSH connection.
2. **Password authentication was used** for this login.
3. **The account name `admin` is easy to guess** and is a common target for password attacks.

## MITRE ATT&CK Reference

| Technique | Relevance |
|---|---|
| [T1021.004 Remote Services: SSH](https://attack.mitre.org/techniques/T1021/004/) | The access method observed |
| [T1110 Brute Force](https://attack.mitre.org/techniques/T1110/) | What to monitor for. Not established by these events |

## Recommendations

- Confirm that `192.168.64.8` and this login were expected.
- Use SSH key authentication, then set `PasswordAuthentication no` in `sshd_config`.
- Disable direct root login and restrict SSH users with `AllowUsers`.
- Consider Fail2ban to block repeated failures.
- Create a Loggly alert for repeated failures, for example 5 or more within 5 minutes. Tune the threshold to your environment.
- Alert on a successful login that follows several failures from the same IP.

## Limitations

- This report is based on two screenshots, not a full log export, so other events may exist.
- The contents of the Loggly notifications attached to the events were not visible.
