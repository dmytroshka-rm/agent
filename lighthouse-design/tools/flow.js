const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
const { spawn } = require('child_process');
const OUT = require('path').join(__dirname, 'shots') + '/'; require('fs').mkdirSync(OUT, { recursive: true });
const srv = spawn('/usr/local/bin/frame-emulator', ['serve', '/opt/frame-emulator/run/type-yh312c1g', '--shell-dir', '/opt/frame-emulator/cache/shell/from-fad1c211dce9b5a8/4fb5fa3e7dbe68b516159c1f7fdc8cba5ef45fac', '--runtime-dir', '/opt/frame-emulator/cache/runtime-checked-8c27e07157be02c7', '--contract', '0.2.47', '--caps-from-meta', '--project', require('path').join(__dirname, '..', 'project')], { stdio: ['ignore', 'pipe', 'inherit'] });
let buf = '';
srv.stdout.on('data', async (d) => {
  buf += d; if (!buf.includes('\n') || srv.started) return; srv.started = true;
  const ready = JSON.parse(buf.split('\n')[0]);
  const br = await chromium.connectOverCDP(ready.cdp);
  const page = await br.contexts()[0].newPage();
  await page.setViewportSize({ width: 1000, height: 1820 });
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto(ready.shellUrl); await page.waitForTimeout(6000);
  const art = () => page.frames().find(f => f.url().startsWith(ready.contentOrigin + '/_f/'));
  const bf = () => page.frames().find(x => x.url() === 'about:srcdoc');
  const open = async (re) => {
    let names = [];
    for (let k = 0; k < 3 && !names.length; k++) {
      if (k) { await art().locator('role=button >> nth=0').evaluate(el => el.click()); await page.waitForTimeout(1200); }
      await art().locator('role=button >> nth=2').evaluate(el => el.click()); await page.waitForTimeout(800);
      names = (await art().locator('role=menuitem').allInnerTexts()).map(t => t.split('\n')[0]);
    }
    const i = names.findIndex(n => re.test(n)); if (i < 0) throw new Error('no board ' + re + ' in ' + names.join('|'));
    await art().locator('role=menuitem').nth(i).evaluate(el => el.click()); await page.waitForTimeout(1500);
  };
  const shot = async (n) => page.screenshot({ path: OUT + n + '.png', clip: { x: 305, y: 512, width: 390, height: 844 } });
  const txt = async () => (await bf().locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 260);
  const click = async (sel) => { await bf().locator(sel).first().dispatchEvent('click'); await page.waitForTimeout(1500); };
  const log = async (n) => { await shot(n); console.log('## ' + n + ': ' + await txt()); };
  try {
    for (const step of require(require('path').join(__dirname, 'steps.js'))) await step({ open, click, log, bf, page });
  } catch (e) { console.log('FAIL', e.message); }
  console.log('errors', JSON.stringify(errs.slice(0, 5)));
  srv.kill(); process.exit(0);
});
