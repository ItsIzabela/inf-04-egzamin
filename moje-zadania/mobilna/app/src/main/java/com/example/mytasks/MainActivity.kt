package com.example.mytasks

import android.graphics.Color
import android.os.Bundle
import android.view.Gravity
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.TextView
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import androidx.core.view.setPadding

class MainActivity : AppCompatActivity() {

    private lateinit var taskInput: EditText
    private lateinit var addButton: Button
    private lateinit var taskContainer: LinearLayout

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

        taskInput = findViewById(R.id.task)
        addButton = findViewById(R.id.addTask)
        taskContainer = findViewById(R.id.taskContainer)

        addButton.setOnClickListener {
            val taskText = taskInput.text.toString().trim()

            if (taskText.isNotEmpty()) {
                addNewTask(taskText)
                taskInput.text.clear()
            }
        }
    }

    private fun addNewTask(taskText: String) {
        val row = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setPadding(0, 8, 0, 8)
        }

        val textView = TextView(this).apply {
            text = taskText
            textSize = 18f
            setTextColor(Color.BLACK)
        }

        val textParams = LinearLayout.LayoutParams(
            0,
            LinearLayout.LayoutParams.WRAP_CONTENT
        ).apply {
            weight = 1f
        }

        val doneButton = Button(this).apply {
            text = "Wykonane"

            setOnClickListener {
                textView.paint.isStrikeThruText = true
                text = "Usun"

                setOnClickListener {
                    taskContainer.removeView(row)
                }
            }
        }

        row.addView(textView, textParams)
        row.addView(doneButton)

        taskContainer.addView(row)
    }
}
