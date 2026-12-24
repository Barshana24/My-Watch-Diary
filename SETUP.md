# Setup

```text
My watch diary, on your own GitHub

This copy does not need Claude. It works even if you lose that account.
Quick start: double-click index.html to use it on this computer only.
For a link that works on every device, do steps 1 to 5 once. About 15 minutes.

Use your personal GitHub account and a personal email address.

1. PUT THE SITE ONLINE
   - The files go in https://github.com/Barshana24/My-Watch-Diary. Keep that repository PUBLIC, or the free website will not work.
   - Upload index.html, refresh.py and the whole data folder.
   - Click Add file, then Create new file. Name it exactly:
         .github/workflows/refresh.yml
     Paste in everything from refresh-workflow.txt. Commit.
   - Click Settings, then Pages. Under Source, choose "GitHub Actions".
   - Open the Actions tab, click "Publish and refresh the watch diary", then Run workflow. Wait for the green tick.
     Your link is https://barshana24.github.io/My-Watch-Diary/

2. MAKE A PRIVATE HOME FOR YOUR DIARY
   - Create a second repository called watch-diary-data. Choose PRIVATE. Tick "Add a README".

3. MAKE A TOKEN
   - Click your photo, then Settings, Developer settings, Personal access tokens, Fine-grained tokens, Generate new token.
   - Repository access: Only select repositories, then watch-diary-data.
   - Permissions: Contents, Read and write.
   - Pick the longest expiry you are happy with. Copy the token.

4. CONNECT IT
   - Open your new link. Click Customise.
   - Under "Sync between devices", enter Barshana24/watch-diary-data and the token. Click Turn on sync.
   - For original posters, also paste your free TMDB key (themoviedb.org, Settings, API).
   - On your phone, open the same link, click Customise and paste the setup code from your computer.

5. BRING YOUR LIST OVER
   - In the claude.ai version, open Profile and click "Save a backup file".
   - Here, open Profile and click "Load a backup file".

THE MONTHLY REFRESH
   - It runs on the 2nd of every month and loads new titles and ratings from IMDb.
   - To run it now: Actions, "Publish and refresh the watch diary", Run workflow.

GOOD TO KNOW
   - Anyone with the link can see the catalog, but not your diary. That stays in the private repository.
   - The setup code and token work like passwords. Do not share them.
   - If the token expires, make a new one and paste it in again. Nothing is lost.
   - IMDb data is for personal, non-commercial use.
```
