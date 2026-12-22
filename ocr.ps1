param([string]$dir)
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null=[Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime]
$null=[Windows.Media.Ocr.OcrEngine,Windows.Foundation,ContentType=WindowsRuntime]
$null=[Windows.Graphics.Imaging.BitmapDecoder,Windows.Graphics,ContentType=WindowsRuntime]
$null=[Windows.Globalization.Language,Windows.Globalization,ContentType=WindowsRuntime]
$as=([System.WindowsRuntimeSystemExtensions].GetMethods()|?{$_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'})[0]
function Wait-Op($op,$t){$k=$as.MakeGenericMethod($t).Invoke($null,@($op));$k.Wait(-1)|Out-Null;$k.Result}
$e=[Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage([Windows.Globalization.Language]::new('en-US'))
if(-not $e){$e=[Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()}
if(-not $e){'NO ENGINE';exit 1}
foreach($f in Get-ChildItem $dir -Filter *.png){
  $out=$f.FullName -replace 'png$','txt'; if(Test-Path $out){continue}
  $sf=Wait-Op ([Windows.Storage.StorageFile]::GetFileFromPathAsync($f.FullName)) ([Windows.Storage.StorageFile])
  $st=Wait-Op ($sf.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
  $dc=Wait-Op ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($st)) ([Windows.Graphics.Imaging.BitmapDecoder])
  $bm=Wait-Op ($dc.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
  $r=Wait-Op ($e.RecognizeAsync($bm)) ([Windows.Media.Ocr.OcrResult])
  $L=foreach($l in $r.Lines){$x0=1e9;$y0=1e9;$x1=0;$y1=0;foreach($w in $l.Words){$b=$w.BoundingRect;$x0=[Math]::Min($x0,$b.X);$y0=[Math]::Min($y0,$b.Y);$x1=[Math]::Max($x1,$b.X+$b.Width);$y1=[Math]::Max($y1,$b.Y+$b.Height)};"{0:N0}`t{1:N0}`t{2:N0}`t{3:N0}`t{4}" -f $x0,$y0,$x1,$y1,$l.Text -replace '(?<=\d),(?=\d{3}\t)',''}
  [IO.File]::WriteAllLines($out,[string[]]@($L)); $st.Dispose(); $bm.Dispose()
}
