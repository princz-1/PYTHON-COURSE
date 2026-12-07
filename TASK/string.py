
# # https://www.businessbloomer.com/wp-content/uploads/2014/11/woocommerce-add-coupon-automatically-to-cart-if-product.png

# # Coupon  = NEW101

apply_coupon = input("Enter Your Coupons :")
print(f"Your Coupons is {apply_coupon}")
apply_coupon = apply_coupon.strip()
apply_coupon = apply_coupon.upper()
print(f"Your Coupons is {apply_coupon}")
new_apply_coupon = apply_coupon.isalnum()
print(f"Your given coupon {apply_coupon} is {new_apply_coupon}")

if apply_coupon == "NEW101" and apply_coupon.isalnum() :
    print(f"Valid coupon {apply_coupon}")
else:
    print(f"Given Coupon {apply_coupon} is INVALID")


print("="*50)
coupon = input("Enter your coupon : ")
#  n e w 1 0 1
#  0 1 2 3 4 5
if len(coupon) == 6 and coupon.upper():
    first_three = coupon[0:3]
    last_three = coupon[3:6]
    new_coupon = coupon.upper()

    if first_three.isalpha() and last_three.isdigit():
        if new_coupon == "NEW101":
            print("Given Coupon is VALID", new_coupon)
        else:
            print("Given Coupon is INVALID", new_coupon)
    else:
        print("Given Coupon is INVALID", new_coupon)
else:
    print("Not a Coupon")




# Work On Following Task To Verify GST Number 
# GST Number Format :- 2(state code) 10(PAN number) 1(Entity Code) 1(Default Character) 1(Check Code) = 22AAAAA0000A1Z5

gst = input("Enter GST number :")
print(f"Original GST number {gst}")

valid_gst = gst.isalnum()
print(f"Valid GST number {gst} is {valid_gst}")

if gst.isalnum() and len(gst) == 15:
    print(f"Original GST {gst}")
    print("Transformed GST number ",gst.upper())
else:
    print(f"Given GST number {gst} INVALID")

print("=" * 50)


gst = input("Enter GST number :")
# print(f"Original GST number {gst}")

if len(gst) == 15:
   first_two_digi = gst[0:2]
   next_five_char = gst[2:7]
   next_four_digi = gst[7:11]
   next_one_char = gst[11:12]
   next_one_digi = gst[12:13]
   next_one_char1 = gst[13:14]
   last_one = gst[-1]

   if first_two_digi.isdigit() and next_five_char.isalpha() and next_four_digi.isdigit() and next_one_char.isalpha() and next_one_digi.isdigit() and next_one_char1.isalpha() and last_one.isdigit():
        
        print(f"Given GST number VALID",gst.upper())
   else:
         print(f"Given GST number INVALID",gst.upper())

else:
    print(f"Not a GST number {gst}")


    