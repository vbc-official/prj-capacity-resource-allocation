<#
.SYNOPSIS
PowerShell runner for standalone skill repository prj-capacity-resource-allocation.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/prj-capacity-resource-allocation'
)

$ErrorActionPreference = 'Stop'
$SkillId = '446'
$SkillSlug = 'prj-capacity-resource-allocation'
$RepoUrl = 'https://github.com/vbc-official/prj-capacity-resource-allocation.git'

$RequiredInputs = @(
    @{ Field = 'Team Roster & Working Days'; Detail = 'Headcount, roles, planning horizon (sprint or quarter), and planned PTO/holidays.' },
    @{ Field = 'Historical Overhead / KTLO'; Detail = 'Average % of time spent on support, incidents, tech debt, and recurring ops.' },
    @{ Field = 'Candidate Initiatives'; Detail = 'Ranked backlog of projects with rough effort estimates (person-weeks or story points).' },
    @{ Field = 'Ramp Factors'; Detail = 'Any new hires or cross-training team members operating at partial velocity.' }
)
$Checklist = @(
    'Capacity Planning Model (Gross Days, PTO, Focus Factor, KTLO, Net Capacity by role).',
    'Stack-ranked Initiative Portfolio with explicit Cut Line and 10-15% buffer.',
    'Team WIP Limit Policy and ''One In, One Out'' intake rule.',
    'Quarterly Planned-vs-Actual calibration summary.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Realistic Team Capacity Planning and WIP Limit Enforcement'
            Category = 'Operations, Projects & Leadership'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
