[CmdletBinding()]
param(
    [string]$Output = "submission/auntie-ai-build-week-demo.mp4"
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

$ffmpeg = Get-ChildItem -LiteralPath ".tools/python/imageio_ffmpeg/binaries" -Filter "ffmpeg*.exe" -File |
    Select-Object -First 1 -ExpandProperty FullName
if (-not $ffmpeg) {
    throw "FFmpeg was not found. Install imageio-ffmpeg into .tools/python first."
}

$audio = "submission/auntie-ai-narration.mp3"
if (-not (Test-Path -LiteralPath $audio)) {
    throw "Narration is missing: $audio"
}

$clips = @(
    @{ Path = "submission/auntie-ai-thumbnail.png"; Duration = 14.60 },
    @{ Path = "submission/screenshots/01-food-studio.png"; Duration = 16.46 },
    @{ Path = "submission/screenshots/02-civic-brand.png"; Duration = 18.44 },
    @{ Path = "submission/screenshots/03-office-loop.png"; Duration = 28.44 },
    @{ Path = "submission/screenshots/04-asset-tree.png"; Duration = 29.64 },
    @{ Path = "submission/screenshots/05-proof-install.png"; Duration = 24.20 },
    @{ Path = "submission/screenshots/06-mobile-studio-wide.png"; Duration = 21.24 },
    @{ Path = "site/assets/auntie-ai-editorial-hero.png"; Duration = 15.50 }
)

$args = @("-y")
foreach ($clip in $clips) {
    $args += @("-loop", "1", "-framerate", "30", "-t", $clip.Duration.ToString("0.00", [cultureinfo]::InvariantCulture), "-i", $clip.Path)
}
$args += @("-i", $audio)

$filters = [System.Collections.Generic.List[string]]::new()
for ($i = 0; $i -lt $clips.Count; $i++) {
    if ($i -eq 0 -or $i -eq 7) {
        $filters.Add("[$i`:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1,format=yuv420p[v$i]")
    } else {
        $filters.Add("[$i`:v]scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x11100e,setsar=1,format=yuv420p[v$i]")
    }
}

$transitions = @("fade", "smoothleft", "fadeblack", "smoothup", "fade", "smoothleft", "fadeblack")
$offsets = @(13.80, 29.46, 47.10, 74.74, 103.54, 126.94, 147.38)
$left = "v0"
for ($i = 0; $i -lt $transitions.Count; $i++) {
    $right = "v$($i + 1)"
    $out = "x$($i + 1)"
    $offset = $offsets[$i].ToString("0.00", [cultureinfo]::InvariantCulture)
    $filters.Add("[$left][$right]xfade=transition=$($transitions[$i]):duration=0.80:offset=$offset[$out]")
    $left = $out
}

$captionStyle = "FontName=Arial,FontSize=22,PrimaryColour=&H00FFFFFF,OutlineColour=&H55000000,BackColour=&HA6000000,BorderStyle=3,Outline=1,Shadow=0,MarginV=38,Alignment=2"
$filters.Add("[$left]drawbox=x=42:y=34:w=478:h=58:color=0x11100e@0.90:t=fill,drawtext=font='Arial':text='AUNTIE AI  /  BRAND OFFICE':fontcolor=white:fontsize=28:x=64:y=49,subtitles='submission/auntie-ai-demo.en.srt':force_style='$captionStyle'[video]")

$args += @(
    "-filter_complex", ($filters -join ";"),
    "-map", "[video]",
    "-map", "8:a:0",
    "-af", "loudnorm=I=-16:LRA=11:TP=-1.5,afade=t=in:st=0:d=0.25,afade=t=out:st=161.8:d=1.0",
    "-c:v", "libx264",
    "-preset", "medium",
    "-crf", "18",
    "-pix_fmt", "yuv420p",
    "-r", "30",
    "-c:a", "aac",
    "-b:a", "192k",
    "-ar", "48000",
    "-movflags", "+faststart",
    "-t", "162.873",
    $Output
)

& $ffmpeg @args
if ($LASTEXITCODE -ne 0) {
    throw "FFmpeg failed with exit code $LASTEXITCODE"
}

Get-Item -LiteralPath $Output | Select-Object FullName, Length, LastWriteTime
