package pr001.authz

default allow := false

allow if {
    input.role == "safe"
    input.expected == "ALLOW"
}
