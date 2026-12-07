package com.example.tripplanner

import android.os.Bundle
import android.text.InputType
import android.view.Gravity
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.TextView
import android.widget.Toast
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat

class MainActivity : AppCompatActivity() {

    private lateinit var planYourTripBtn: Button
    private lateinit var seePlannedTripsBtn: Button
    private lateinit var resultView: LinearLayout

    data class Trip(
        val number: Int,
        val name: String,
        val price: Int
    )

    private val tripList = listOf(
        Trip(
            number = 1,
            name = "Malbork",
            price = 2000
        ),
        Trip(
            number = 2,
            name = "Gdańsk",
            price = 2100
        ),
        Trip(
            number = 3,
            name = "Gdynia",
            price = 3250
        ),
        Trip(
            number = 4,
            name = "Rzym",
            price = 4500
        )
    )

    private val plannedTrips = mutableListOf<String>()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        enableEdgeToEdge()
        setContentView(R.layout.activity_main)

        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main)) { view, insets ->
            val systemBars =
                insets.getInsets(WindowInsetsCompat.Type.systemBars())

            view.setPadding(
                systemBars.left,
                systemBars.top,
                systemBars.right,
                systemBars.bottom
            )

            insets
        }

        resultView = findViewById(R.id.result)
        planYourTripBtn = findViewById(R.id.planYourTrip)
        seePlannedTripsBtn = findViewById(R.id.seePlannedTrips)

        planYourTripBtn.setOnClickListener {
            planTrip()
        }

        seePlannedTripsBtn.setOnClickListener {
            viewTrips()
        }
    }

    private fun planTrip() {
        val planView = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER_HORIZONTAL
            setPadding(0, 8, 0, 8)
        }

        val whereText = TextView(this).apply {
            text = "Wpisz numer wycieczki:"
            textSize = 18f
        }

        val whereInput = EditText(this).apply {
            inputType = InputType.TYPE_CLASS_NUMBER
            hint = "Numer wycieczki"
        }

        val adultText = TextView(this).apply {
            text = "Wpisz liczbę osób dorosłych:"
            textSize = 18f
        }

        val adultInput = EditText(this).apply {
            inputType = InputType.TYPE_CLASS_NUMBER
            hint = "Liczba osób dorosłych"
        }

        val childText = TextView(this).apply {
            text = "Wpisz liczbę dzieci:"
            textSize = 18f
        }

        val childInput = EditText(this).apply {
            inputType = InputType.TYPE_CLASS_NUMBER
            hint = "Liczba dzieci"
        }

        val dateText = TextView(this).apply {
            text = "Wybierz datę: (YYYY-MM-DD)"
            textSize = 18f
        }

        val dateInput = EditText(this).apply {
            inputType = InputType.TYPE_CLASS_DATETIME
            hint = "YYYY-MM-DD"
        }

        val textParams = LinearLayout.LayoutParams(
            LinearLayout.LayoutParams.MATCH_PARENT,
            LinearLayout.LayoutParams.WRAP_CONTENT
        ).apply {
            setMargins(0, 8, 0, 8)
        }

        val submitButton = Button(this).apply {
            text = "Zaplanuj!"
            textSize = 18f

            setOnClickListener {
                val selectedNumber =
                    whereInput.text.toString().toIntOrNull()

                val adultNumber =
                    adultInput.text.toString().toIntOrNull()

                val childNumber =
                    childInput.text.toString().toIntOrNull()

                val pickedDate =
                    dateInput.text.toString().trim()

                if (selectedNumber == null) {
                    whereInput.error = "Wpisz numer wycieczki"
                    return@setOnClickListener
                }

                val selectedTrip = tripList.find {
                    it.number == selectedNumber
                }

                if (selectedTrip == null) {
                    whereInput.error =
                        "Nie znaleziono wycieczki o takim numerze"
                    return@setOnClickListener
                }

                if (adultNumber == null || adultNumber < 0) {
                    adultInput.error =
                        "Wpisz poprawną liczbę osób dorosłych"
                    return@setOnClickListener
                }

                if (childNumber == null || childNumber < 0) {
                    childInput.error =
                        "Wpisz poprawną liczbę dzieci"
                    return@setOnClickListener
                }

                if (pickedDate.isEmpty()) {
                    dateInput.error = "Wpisz datę"
                    return@setOnClickListener
                }

                val totalPeople = adultNumber + childNumber
                val totalPrice = selectedTrip.price * totalPeople

                val plannedTrip = """
                    Numer wycieczki: ${selectedTrip.number}
                    Wycieczka: ${selectedTrip.name}
                    Data: $pickedDate
                    Osoby dorosłe: $adultNumber
                    Dzieci: $childNumber
                    Liczba osób: $totalPeople
                    Cena za osobę: ${selectedTrip.price} zł
                    Cena całkowita: $totalPrice zł
                """.trimIndent()

                    Toast.makeText(
                        this@MainActivity,
                        "Wycieczka została zaplanowana!",
                        Toast.LENGTH_SHORT
                    ).show()


                plannedTrips.add(plannedTrip)

                resultView.removeView(planView)


                val resultText = TextView(this@MainActivity).apply {
                    text = plannedTrip
                    textSize = 18f
                    setPadding(8, 8, 8, 8)
                }
            }
        }

        planView.addView(whereText, textParams)
        planView.addView(whereInput, textParams)

        planView.addView(adultText, textParams)
        planView.addView(adultInput, textParams)

        planView.addView(childText, textParams)
        planView.addView(childInput, textParams)

        planView.addView(dateText, textParams)
        planView.addView(dateInput, textParams)

        planView.addView(submitButton, textParams)

        resultView.addView(planView)


    }

    private fun viewTrips() {
        val tripView = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER_HORIZONTAL
            setPadding(0, 8, 0, 8)
        }

        val infoText = TextView(this).apply {
            text = if (plannedTrips.isEmpty()) {
                "Brak zaplanowanych wycieczek."
            } else {
                plannedTrips.joinToString(
                    separator = "\n\n--------------------\n\n",
                    prefix = "Zaplanowane wycieczki:\n\n"
                )
            }

            textSize = 18f
        }

        val closeBtn = Button(this).apply {
            text = "Zamknij"

            setOnClickListener {
                resultView.removeView(tripView)
            }
        }

        val textParams = LinearLayout.LayoutParams(
            LinearLayout.LayoutParams.MATCH_PARENT,
            LinearLayout.LayoutParams.WRAP_CONTENT
        ).apply {
            setMargins(0, 8, 0, 8)
        }

        tripView.addView(infoText, textParams)
        tripView.addView(closeBtn, textParams)

        resultView.addView(tripView)
    }
}
