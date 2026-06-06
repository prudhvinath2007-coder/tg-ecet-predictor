const API = "http://127.0.0.1:5000";

// =========================
// LOAD OPTIONS
// =========================

loadOptions();

async function loadOptions() {

    const res = await fetch(
        API + "/api/options"
    );

    const data = await res.json();

    fillSelect(
        "category",
        data.categories
    );

    fillSelect(
        "gender",
        data.genders
    );

    fillSelect(
        "region",
        data.regions
    );

    renderBranches(
        data.preferred_branches
    );
}

// =========================
// FILL SELECT
// =========================

function fillSelect(id, items) {

    const select =
        document.getElementById(id);

    select.innerHTML = "";

    items.forEach(item => {

        const option =
            document.createElement(
                "option"
            );

        option.value = item;
        option.textContent = item;

        select.appendChild(option);
    });
}

// =========================
// RENDER BRANCH CARDS
// =========================

function renderBranches(branches) {

    const container =
        document.getElementById(
            "branches"
        );

    container.innerHTML = "";

    Object.keys(branches)
        .forEach(key => {

            container.innerHTML += `
                <div
                    class="branch-item"
                    data-value="${key}"
                >

                    <h4>
                        ${key.replace(
                            "_RELATED",
                            ""
                        )}
                    </h4>

                    <p>
                        ${branches[key]}
                    </p>

                </div>
            `;
        });

    document
        .querySelectorAll(
            ".branch-item"
        )
        .forEach(card => {

            card.addEventListener(
                "click",
                () => {

                    card.classList.toggle(
                        "selected"
                    );
                }
            );
        });
}

// =========================
// PREDICT BUTTON
// =========================

document
    .getElementById(
        "predictBtn"
    )
    .addEventListener(
        "click",
        predict
    );

// =========================
// PREDICT
// =========================

async function predict() {

    const rank =
        document.getElementById(
            "rank"
        ).value;

    const category =
        document.getElementById(
            "category"
        ).value;

    const gender =
        document.getElementById(
            "gender"
        ).value;

    const region =
        document.getElementById(
            "region"
        ).value;

    const preferred_branches =
        [...document.querySelectorAll(
            ".branch-item.selected"
        )]
        .map(card =>
            card.dataset.value
        );

    if (!rank) {

        alert(
            "Please enter your rank."
        );

        return;
    }

    if (
        preferred_branches.length === 0
    ) {

        alert(
            "Please select at least one branch."
        );

        return;
    }

    const btn =
        document.getElementById(
            "predictBtn"
        );

    btn.disabled = true;
    btn.innerHTML =
        "⏳ Analyzing Cutoffs...";

    const res =
        await fetch(
            API + "/api/predict",
            {
                method: "POST",

                headers: {
                    "Content-Type":
                        "application/json"
                },

                body: JSON.stringify({
                    rank,
                    category,
                    gender,
                    region,
                    preferred_branches
                })
            }
        );

    const data =
        await res.json();

    btn.disabled = false;

    btn.innerHTML =
        "🔍 Predict Colleges";

    renderSummary(
        data.summary
    );

    renderResults(
        data.results
    );
}

// =========================
// SUMMARY
// =========================

function renderSummary(summary) {

    document.getElementById(
        "summary"
    ).innerHTML = `

        <div class="summary-card">
            <h3>📊 Results</h3>
            <h2>${summary.total_results}</h2>
        </div>

        <div class="summary-card">
            <h3>🏆 Dream</h3>
            <h2>${summary.dream}</h2>
        </div>

        <div class="summary-card">
            <h3>🎯 Target</h3>
            <h2>${summary.target}</h2>
        </div>

        <div class="summary-card">
            <h3>✅ Safe</h3>
            <h2>${summary.safe}</h2>
        </div>

    `;
}

// =========================
// RESULTS
// =========================

function renderResults(results) {

    let html = "";

    results.forEach(r => {

        html += `

        <div
            class="result-card ${r.prediction.toLowerCase()}"
        >

            <h3>
                ${r.college}
            </h3>

            <p>
                <strong>
                    ${r.branch}
                </strong>
            </p>

            <p>
                ${r.college_name}
            </p>

            <p>
                Closing Rank:
                <strong>
                    ${r.closing_rank}
                </strong>
            </p>

            <p>
                Seat:
                ${r.seat_category}
            </p>

            <p>
                Prediction:
                <strong>
                    ${r.prediction}
                </strong>
            </p>

        </div>

        `;
    });

    document.getElementById(
        "results"
    ).innerHTML = html;
}

// =========================
// SEARCH
// =========================

document
    .getElementById(
        "searchCollege"
    )
    .addEventListener(
        "input",
        function () {

            const search =
                this.value
                .toLowerCase();

            document
                .querySelectorAll(
                    ".result-card"
                )
                .forEach(card => {

                    const text =
                        card.innerText
                        .toLowerCase();

                    card.style.display =
                        text.includes(search)
                        ? "block"
                        : "none";
                });
        }
    );