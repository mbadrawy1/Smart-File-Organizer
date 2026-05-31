from organizer import FileOrganizer

# 1. بنحدد مسار الفولدر اللي عايزين ننظمه
target_folder = "test_folders"

# 2. بنعمل نسخة (Object) من الكلاس ونديله المسار
my_organizer = FileOrganizer(target_folder)


# 3. بنطلب منه يعمل الشغلانة
organized, skipped, total = my_organizer.organize_files()

print("\n--- Summary ---")
print(f"Files organized: {organized}")
print(f"Files skipped (duplicates/errors): {skipped}")
print(f"Total files processed: {total}")