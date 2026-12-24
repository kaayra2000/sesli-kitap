async (page) => {
  // Videoları verilen anahtar sırasıyla "En alta taşı" yaparak dizer; listenin sonu kitabın son bölümü olur.
  const sira = globalThis.__SIRA;
  await page.locator('ytd-playlist-video-renderer').first().waitFor();
  await page.waitForTimeout(5000);  // liste dolmadan başlanırsa ilk videolar atlanır
  const log = [];
  for (const anahtar of sira) {
    const v = page.locator('ytd-playlist-video-renderer').filter({ hasText: anahtar });
    if (!(await v.count())) continue;
    await v.first().hover();
    await v.first().locator('ytd-menu-renderer button').last().click();
    await page.waitForTimeout(1000);
    const alt = page.locator('ytd-menu-popup-renderer :is(ytd-menu-service-item-renderer, tp-yt-paper-item, yt-list-item-view-model)').filter({ hasText: 'En alta taşı' }).first();
    if (!(await alt.isVisible().catch(() => false))) { log.push(anahtar + ': yok'); await page.keyboard.press('Escape'); continue; }
    await alt.click();
    await page.waitForTimeout(2500);
    log.push(anahtar);
  }
  await page.reload();
  await page.waitForTimeout(5000);
  const son = await page.locator('ytd-playlist-video-renderer #video-title').evaluateAll(a => a.map(x => x.innerText));
  return log.join(' > ') + ' || SIRA: ' + son.join(' / ');
}
