param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$Args
)
Write-Host "Number of arguments: $($Args.Count)"
for ($i=0; $i -lt $Args.Count; $i++) {
    Write-Host "Arg[$i]: $($Args[$i])"
}