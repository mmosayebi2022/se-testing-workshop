این دو تست به خاطر باگ در خود برنامه fail نشدن؛ انتظارِ (assertion) تست‌ها با پیام واقعی سایت نمی‌خونه. سایت (به نظر SauceDemo میاد) رفتار درستی داره، ولی تست‌ها متن اشتباهی رو انتظار دارن.
۱. test_empty_password
انتظار تست: Password is required
پیام واقعی سایت: Epic sadface: Password required
تفاوت در یک کلمه است: سایت می‌گه «Password required» ولی تست دنبال «Password is required» می‌گرده. چون to_contain_text دنبال زیررشته‌ی دقیق می‌گرده، پیدا نمی‌کنه.
راه‌حل:
expect(login_page.error_message).to_contain_text("Password required")
۲. test_locked_out_user
انتظار تست: locked out
پیام واقعی سایت: Epic sadface: Username and password do not match any user in this service
اینجا مشکل فقط املا نیست. پیام واقعی اصلاً درباره‌ی قفل بودن کاربر نیست و همون پیام «اطلاعات ورود اشتباه» رو نشون داده. احتمالاً یکی از این دو حالت پیش اومده:
کاربر locked_out_user در این سایت وجود نداره یا با این پسورد تعریف نشده. روی سایت اصلی SauceDemo این کاربر معمولاً پیام «Sorry, this user has been locked out» می‌ده، پس شاید به یک clone یا نسخه‌ی دیگه از سایت وصل شدی. base_url رو چک کن.
تست رو بر اساس حدس نوشته شده و پیام واقعی رو هیچ‌وقت دستی بررسی نکردن.
برای بررسی، دستی با همین کاربر و پسورد وارد سایت شو و ببین چه پیامی می‌گیری. اگه پیام «locked out» می‌بینی، مشکل از محیط تست یا سایت دیگه‌ایه. اگه همین پیام «do not match» رو می‌بینی، انتظار تست رو اصلاح کن:
expect(login_page.error_message).to_contain_text("do not match any user")
نکته‌ی جانبی
اگه می‌خوای تست‌ها کمتر شکننده باشن، به جای تطبیق متن کامل می‌تونی پیام‌ها رو یک‌جا توی یک ثابت (constant) یا دیکشنری نگه داری، یا فقط بخش کلیدی پیام رو چک کنی.
اون warning آخر (PytestRemovedIn10Warning) به fail شدن ربطی نداره و فقط درباره‌ی یک fixture با سطح session هست که به شکل متد instance تعریف شده.
اگه کد login_page.py یا فایل تست رو بفرستی، دقیق‌تر می‌تونم کمک کنم.
