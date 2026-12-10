// YouTube yükleme, 4 adım: A (video seç) / B (başlık, küçük resim seç) / C (ayarlar, altyazı seç) / D (yayınla) / E (taslak kaldıysa yayınla).
// Dosya seçme pencereleri Playwright MCP browser_file_upload ile doldurulur; __BILGI yerine bölüm bilgisi yazılır.

// A
async (page) => {
  await page.goto('https://studio.youtube.com/channel/UCsIpNwWtvHmQfXkpOsa_n4w/videos/upload?d=ud');
  await page.waitForTimeout(4000);
  await page.getByRole('button', { name: 'Dosya seç' }).click();
  return 'video dosyası seçilecek';
}
// B
async (page) => {
  const B = __BILGI;
  await page.waitForTimeout(7000);
  await page.evaluate(async (B) => {
    const tb = [...document.querySelectorAll('ytcp-uploads-dialog #textbox')];
    for (const [el, val] of [[tb[0], B.baslik], [tb[1], B.acik]]) {
      el.focus(); document.execCommand('selectAll'); document.execCommand('insertText', false, val);
      await new Promise(r => setTimeout(r, 500));
    }
  }, B);
  await page.locator('ytcp-uploads-dialog').getByRole('button', { name: 'Dosya yükle' }).first().click();
  return 'küçük resim seçilecek';
}
// C
async (page) => {
  const B = __BILGI;
  const d = page.locator('ytcp-uploads-dialog');
  await page.waitForTimeout(2500);
  await d.locator('ytcp-video-metadata-playlists ytcp-dropdown-trigger').click();
  await page.waitForTimeout(1500);
  const kutu = page.getByRole('checkbox', { name: B.liste });
  await kutu.locator('xpath=..').click();
  await page.waitForTimeout(600);
  await page.getByRole('button', { name: 'Bitti' }).click();
  await page.waitForTimeout(1000);
  const pl = (await d.locator('ytcp-video-metadata-playlists').innerText()).replace(/\s+/g, ' ');
  await d.locator('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]').click();
  const toggle = d.locator('#toggle-button');
  if (/göster|Daha fazla/.test(await toggle.innerText())) await toggle.click();
  await page.waitForTimeout(1500);
  await page.getByRole('radio', { name: 'Hayır, videom ücretli tanıtım' }).click();
  await page.getByRole('radio', { name: 'Evet, yapay zeka kullanıldı' }).click();
  const tag = d.locator('#tags-container input').first();
  await tag.click(); await tag.fill(B.etiketler + ','); await page.keyboard.press('Enter');
  const dil = d.locator('ytcp-form-language-input, #language-input').first();
  await dil.locator('ytcp-dropdown-trigger, #select').first().click();
  await page.waitForTimeout(1200);
  await page.locator('tp-yt-paper-item').filter({ hasText: /^\s*Türkçe\s*$/ }).first().click();
  await page.waitForTimeout(800);
  const dl = (await dil.innerText()).replace(/\s+/g, ' ');
  await d.locator('#next-button').click();
  await page.waitForTimeout(2500);
  await d.locator('#subtitles-button').first().click();
  await page.waitForTimeout(2500);
  await page.getByRole('button', { name: /^Dosya yükle Altyazı/ }).click();
  await page.waitForTimeout(1500);
  await page.getByRole('button', { name: 'Devam' }).click();
  return 'liste: ' + pl + ' | ' + dl + ' | altyazı dosyası seçilecek';
}
// D
async (page) => {
  const d = page.locator('ytcp-uploads-dialog');
  await page.waitForTimeout(6000);
  await page.getByRole('button', { name: 'Bitti' }).last().click();
  await page.waitForTimeout(3000);
  await d.locator('#step-badge-3').click(); await page.waitForTimeout(3000);
  await d.locator('tp-yt-paper-radio-button[name="PUBLIC"]').click();
  await page.waitForTimeout(1000);
  const link = await d.locator('a[href*="youtu.be"]').first().getAttribute('href').catch(() => null);
  // Yayınla düğmesi yükleme bitmeden basılırsa video taslak kalıyor: "Video yayınlandı" görünene dek bekle, gerekirse yeniden bas.
  let ok = false;
  for (let i = 0; i < 40 && !ok; i++) {
    const btn = d.locator('#done-button');
    if (await btn.isVisible().catch(() => false) && (await btn.getAttribute('aria-disabled')) !== 'true') await btn.click().catch(() => {});
    await page.waitForTimeout(15000);
    ok = await page.getByText('Video yayınlandı').first().isVisible().catch(() => false);
  }
  return (ok ? 'LINK ' : 'UYARI: yayınlanmadı, taslak olabilir. LINK ') + link;
}
// E
async (page) => {
  // D "UYARI" dönerse: Studio içerik listesinde bu başlıklı taslağı Görünürlük adımından herkese açık yayınlar.
  const B = __BILGI;
  await page.goto('https://studio.youtube.com/channel/UCsIpNwWtvHmQfXkpOsa_n4w/videos/upload');
  await page.waitForTimeout(6000);
  const row = page.locator('ytcp-video-row').filter({ hasText: B.baslik.split(' | ')[0] }).first();
  await row.hover();
  const ed = row.getByText('Taslağı düzenle');
  if (!(await ed.count())) return 'taslak değil: ' + (await row.innerText()).replace(/\s+/g, ' ').slice(-60);
  await ed.click();
  await page.waitForTimeout(5000);
  const d = page.locator('ytcp-uploads-dialog');
  await d.locator('#step-badge-3').click();
  await page.waitForTimeout(3000);
  await d.locator('tp-yt-paper-radio-button[name="PUBLIC"]').click();
  await page.waitForTimeout(1500);
  await d.locator('#done-button').click();
  await page.waitForTimeout(8000);
  const ok = await page.getByText('Video yayınlandı').first().isVisible().catch(() => false);
  return ok ? 'YAYINLANDI' : 'UYARI: hâlâ yayınlanmadı';
}
