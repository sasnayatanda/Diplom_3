## Установить зависимости
pip install -r requirements.txt

## Запуск тестов в хром
pytest --browser=chrome --headless -v --alluredir=allure_results

## Запуск тестов в файерфокс
pytest --browser=firefox --headless -v --alluredir=allure_results

## генерация отчета в аллюр
allure generate allure_results --clean -o allure_report

## Открыть отчет
allure open allure_report
