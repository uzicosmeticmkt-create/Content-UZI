# โปสเตอร์ไลฟ์บนเรือ (KWAN & DR.POP x Nauta)

- `poster.html`: เลย์เอาต์โปสเตอร์ 1080x1920 (ข้อความทั้งหมดเป็นตัวอักษรจริง แก้ไขได้)
- `subject.png`: ภาพคน+เรือแบบตัดพื้นหลัง (BiRefNet) ไว้วางบนพื้นหลังใหม่
- `photo_clean.png`: ภาพต้นฉบับที่ลบตัวหนังสือเก่าออกแล้ว (LaMa)
- `bottom.png`: ส่วนล่างของโปสเตอร์เดิม (แถบ TikTok, สิทธิประโยชน์, ช่องทางติดต่อ)
- `flags.png`: ธงไทย–จีน

เรนเดอร์ (ต้องมี Playwright):

    node render.js <ภาพพื้นหลัง> <show|hide> <ไฟล์ผลลัพธ์.png> [scale]

- พื้นหลังเดิม: `node render.js photo_clean.png hide out.png`
- พื้นหลังใหม่ (เช่น ICONSIAM): `node render.js iconsiam.jpg show out.png`
