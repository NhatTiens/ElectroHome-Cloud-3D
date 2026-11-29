import {test,expect,type Page} from '@playwright/test';

function liveResponses(page: Page) {
  return Promise.all(['/health','/api/v1/version','/ready'].map(path =>
    page.waitForResponse(response => new URL(response.url()).pathname === path &&
      response.request().method() === 'GET')));
}

test('dashboard reflects live API and PostgreSQL via proxy',async({page})=>{
  const first=liveResponses(page);
  await page.goto('/');
  for (const response of await first) expect(response.status()).toBe(200);
  await expect(page.getByTestId('api-status')).toHaveText('Đã kết nối');
  await expect(page.getByTestId('db-status')).toHaveText('Đã kết nối');
  await expect(page.getByTestId('api-version')).toHaveText('0.1.0');
  const retry=liveResponses(page);
  await page.getByRole('button',{name:'Kiểm tra lại'}).click();
  for (const response of await retry) expect(response.status()).toBe(200);
  await expect(page.getByTestId('db-status')).toHaveText('Đã kết nối');
});
