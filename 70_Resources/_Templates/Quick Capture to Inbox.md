<%*
const ttl = await tp.system.prompt('Quick capture title');
const labels = ['Personal', 'Work', 'Project', 'Career', 'Research'];
const values = ['#area/personal', '#area/work', '#area/project', '#area/career', '#area/research'];
const sel = await tp.system.suggester(labels, values);
const fname = `${tp.date.now('YYYY-MM-DD HHmm')} - ${ttl || 'Quick Capture'}`;
await tp.file.move(`00_Inbox/${fname}.md`);
const created = tp.date.now('YYYY-MM-DD HH:mm');
const area = sel || '';
-%>
---
created: <%= created %>
area: <%= area %>
type: inbox
---
# <%= ttl || 'Quick Capture' %>

## Notes
- 

## Tasks
- [ ] <%= area %> #status/todo

## Links
- 
