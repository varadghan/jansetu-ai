def check_eligibility(scheme, profile):

    scheme_id = scheme["id"]

    age = profile.get("age")
    income = profile.get("income")
    state = profile.get("state")
    occupation = profile.get("occupation")

    passed = []
    failed = []
    pending = []


    def check(condition, message):

        if condition is None:
            pending.append(message)

        elif condition:
            passed.append(message)

        else:
            failed.append(message)


    # Maharashtra-specific schemes

    if scheme_id in [3, 4, 5, 6, 7]:

        check(
            None if state is None else state == "Maharashtra",
            "Maharashtra residence condition"
        )


    # Farmer schemes

    if scheme_id in [1, 2]:

        check(
            None if occupation is None else occupation == "Farmer",
            "Farmer occupation"
        )

        pending.append(
            "Land, crop and official eligibility conditions"
        )


    # Student schemes

    if scheme_id in [3, 5, 6, 7]:

        check(
            None if occupation is None else occupation == "Student",
            "Student occupation"
        )

        pending.append(
            "Education, admission and category requirements"
        )


    # Scholarship income conditions

    if scheme_id in [3, 5]:

        check(
            None if income is None else income <= 800000,
            "Annual family income up to Rs. 8 lakh"
        )



    # Post-Matric Scholarship income condition

    if scheme_id == 6:

        check(
            None if income is None else income <= 250000,
            "Annual parental or guardian income up to Rs. 2.5 lakh"
        )



    # Freeship income condition

    if scheme_id == 7:

        check(
            None if income is None else income > 250000,
            "Annual family income above Rs. 2.5 lakh"
        )


      # Old Age Pension

    if scheme_id == 4:

        if age is None:

            pending.append("Age verification required")

        elif age < 60:

            failed.append("Minimum national pension age is 60")

        elif age < 65:

            pending.append(
                "National pension age starts at 60, but "
                "Maharashtra lists 65. Verify with local authority."
            )

        else:

            passed.append("Age 65 years or above")

        pending.append("BPL and pension eligibility rules")


    # Ujjwala Yojana

    if scheme_id == 8:

        check(
            None if age is None else age >= 18,
            "Age 18 years or above"
        )

        pending.append(
            "Applicant and household LPG requirements"
        )


    # Atal Pension Yojana

    if scheme_id == 9:

        check(
            None if age is None else 18 <= age <= 40,
            "Entry age between 18 and 40 years"
        )

        pending.append(
            "Bank account and income taxpayer conditions"
        )


    # PM SVANidhi

    if scheme_id == 11:

        check(
            None if occupation is None else occupation == "Street Vendor",
            "Street vendor occupation"
        )

        pending.append("Vending certificate requirements")


    # PM Vishwakarma

    if scheme_id == 12:

        check(
            None if age is None else age >= 18,
            "Age 18 years or above"
        )

        check(
            None if occupation is None else occupation == "Artisan",
            "Artisan occupation"
        )

        pending.append("Approved trade and family restrictions")


    # PM Jeevan Jyoti Bima Yojana

    if scheme_id == 14:

        check(
            None if age is None else 18 <= age <= 50,
            "Entry age between 18 and 50 years"
        )

        pending.append("Bank account and premium requirements")

    # Pradhan Mantri Suraksha Bima Yojana

    if scheme_id == 15:

        check(
            None if age is None else 18 <= age <= 70,
            "Enrolment age between 18 and 70 years"
        )

        pending.append(
            "Bank account, enrolment and auto-debit conditions"
        )

    # Additional conditions

    pending.append(
        "Remaining official eligibility conditions must be verified"
    )


    # Final preliminary status

    if failed:

        status = "Does not match selected conditions"
        
    elif scheme_id == 4 and age is not None and 60 <= age < 65:

        status = "More information required"

    elif passed:

        status = "Potentially eligible"

    else:

        status = "More information required"


    return {
        "status": status,
        "passed": passed,
        "failed": failed,
        "pending": pending
    }